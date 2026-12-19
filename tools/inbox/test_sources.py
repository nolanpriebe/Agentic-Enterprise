"""Exercise X evidence with synthetic responses, without network or reviewers."""
import json
import shutil
import unittest
from unittest.mock import patch

from . import sources, video

POST = "https://x.com/user/status/1?s=tracking"
PHOTO = "https://pbs.twimg.com/media/trial.png"
CLIP = "https://video.twimg.com/ext_tw_video/1/pu/vid/trial.mp4?tag=12"
PNG = bytes.fromhex(  # One pixel
    "89504e470d0a1a0a0000000d4948445200000001000000010802000000907753de"
    "0000000c49444154789c635036710500011a009d8db6327f0000000049454e44ae426082")


class EvidenceTests(unittest.TestCase):
    def read(self, **fields):
        reply = json.dumps({"tweet": {"id": "1", **fields}})
        with patch.object(sources, "download", return_value=reply) as fetch:
            posts = sources.public_post(POST)
        fetch.assert_called_once_with("https://api.fxtwitter.com/i/status/1", 512_000)
        return posts

    def test_article_body_survives_empty_caption_and_keeps_quote_separate(self):
        article = {"title": "Trial", "preview_text": "Preview only",
                   "content": {"blocks": [{"text": "Before"}, {"text": "After"}]}}
        for caption in ("", "See the trial"):
            post, quote = self.read(text=caption, article=article, quote={"id": "2", "text": "Original"})
            self.assertEqual(post["text"].split(), (caption + " Trial Before After").split())
            self.assertEqual(quote, {"url": "https://x.com/i/status/2", "text": "Original",
                                     "photos": [], "videos": []})

    def test_quoted_article_keeps_figures_and_one_public_mp4_per_clip(self):
        variants = [{"url": "https://video.twimg.com/list.m3u8"},
                    {"url": CLIP.replace("video.twimg.com", "other.org"), "bitrate": 300},
                    {"url": CLIP, "bitrate": 200, "content_type": "video/mp4"},
                    {"url": "https://video.twimg.com/small.mp4", "bitrate": 100}]
        image = {"media_id": "3", "media_info": {"original_img_url": PHOTO}}
        clip = {"media_info": {"video_info": {"variants": variants}}}
        article = {"content": {"blocks": [{"text": "Watch the rollback."}]},
                   "cover_media": image, "media_entities": [image, clip]}
        post, quote = self.read(text="Comment", quote={"id": "2", "text": "", "article": article})
        self.assertEqual(post["text"], "Comment")
        self.assertEqual(quote["photos"], [PHOTO])
        self.assertEqual(quote["videos"], [CLIP])

    def test_embeds_keep_their_context_and_require_the_referenced_image(self):
        content = {"blocks": [{"text": "Old rule"}, {"type": "atomic", "text": "",
                               "entityRanges": [{"key": 0}]}, {"text": "Fixed rule"}],
                   "entityMap": [{"key": "0", "value": {"type": "MARKDOWN", "data": {"markdown": "x > 100"}}}]}
        post, = self.read(article={"content": content})
        self.assertEqual(post["text"].split(), "Old rule x > 100 Fixed rule".split())
        content["entityMap"][0]["value"] = {"type": "MEDIA", "data": {"mediaItems": [{"mediaId": "4"}]}}
        with self.assertRaises(video.MissingEvidence):
            self.read(text="Comment", article={"content": content})
        image = {"media_id": "4", "media_info": {"original_img_url": PHOTO}}
        post, = self.read(article={"content": content, "media_entities": [image]})
        self.assertEqual(post["photos"], [PHOTO])

    def test_inaccessible_evidence_cannot_leave_just_the_caption(self):
        body = {"blocks": [{"text": "Results"}]}
        for fields in ({"quote": {"type": "tombstone"}}, {"quote": "unavailable"}, {"quote": {}},
                       {"quote": {"id": "2", "text": "See https://x.com/i/article/3"}},
                       {"article": {"preview_text": "Preview"}}, {"article": {"content": {"blocks": [{}]}}},
                       {"article": {"content": {"blocks": [{"text": " "}]}}},
                       {"article": {"content": body, "media_entities": [{"video_info": {"variants": []}}]}},
                       {"article": {"content": body, "media_entities": [{"original_img_url": "https://other.org/a.jpg"}]}},
                       {"media": {"photos": [{"url": PHOTO + "?name=" + str(i)} for i in range(5)]}}):
            with self.subTest(fields=fields), self.assertRaises(video.MissingEvidence):
                self.read(text="Comment", **fields)

    @unittest.skipUnless(shutil.which("ffmpeg"), "Local ffmpeg unavailable")
    def test_png_reaches_the_jpeg_wire(self):
        with patch.object(sources, "download", return_value=PNG) as fetch:
            image = sources.photo(PHOTO)
        fetch.assert_called_once_with(PHOTO, 8_000_000)
        self.assertTrue(image.startswith(b"\xff\xd8") and image.endswith(b"\xff\xd9"))

    def test_no_network_fallback_for_bad_images_or_missing_converter(self):
        with patch.object(sources, "download", side_effect=[PNG[:-1], PNG]) as fetch, \
                patch("subprocess.run", side_effect=FileNotFoundError) as convert:
            for url in (PHOTO.replace("twimg.com", "twimg.com.other.org"), PHOTO, PHOTO):
                with self.assertRaises(video.MissingEvidence):
                    sources.photo(url)
            self.assertEqual(fetch.call_count, 2)
            convert.assert_called_once()
