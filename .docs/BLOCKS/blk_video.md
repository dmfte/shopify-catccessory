# blk_video

## Purpose

Uploaded, YouTube or Vimeo video.

## Settings

| id | type | default | label |
|---|---|---|---|
| `video` | video |  | Video |
| `video_url` | video_url |  | Video link |
| `title` | text |  | Title |
| `poster` | image_picker |  | Cover image |
| `captions_url` | url |  | Captions file |
| `transcript` | richtext |  | Transcript |
| `autoplay` | checkbox | `false` | Play automatically |
| `ratio` | select: `wide`, `classic`, `square`, `portrait` | `wide` | Shape |

Shared settings: color scheme, visibility, border and corner radius, paddings and top/bottom margins (`number`, with `_mobile` twins). See [CONVENTIONS](CONVENTIONS.md).

## Accessibility

- Takes a captions file (.vtt) and a transcript.
- Autoplay is muted, looped, off for reduced motion, and always has a pause button.
- Set the title: it names the player.

## Nesting

No children. Accepted by any container through `@theme`; both flex blocks recommend it in the picker.

## Notes

- Nothing is downloaded before play (`preload="none"`), or before the video is in view when it autoplays.
- Vimeo and YouTube load lazily, in privacy mode.
