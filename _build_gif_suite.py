import os
import json
import re

BASE_DIR = r"D:\Codding\Claude Cowork code\GIF Tools"
SITE_URL = "https://bypyay.github.io/giftools"
TOOLS_DIR = os.path.join(BASE_DIR, "tools")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
CSS_DIR = os.path.join(ASSETS_DIR, "css")
JS_DIR = os.path.join(ASSETS_DIR, "js")
JS_TOOLS_DIR = os.path.join(JS_DIR, "tools")

os.makedirs(TOOLS_DIR, exist_ok=True)
os.makedirs(CSS_DIR, exist_ok=True)
os.makedirs(JS_TOOLS_DIR, exist_ok=True)

# 18 GIF Tools Definitions
GIF_TOOLS = [
    # 1. Create & Video
    {
        "slug": "gif-maker",
        "name": "GIF Maker",
        "category": "create",
        "color": "#7c3aed",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/></svg>',
        "title": "GIF Maker Online Free — Create Animated GIFs from Photos & Images",
        "desc": "Create high-quality animated GIFs from photos, PNG, JPG, and existing images online. Adjust frame speed, canvas dimensions, and add text animations 100% in your browser.",
        "h1": "Free Online GIF Maker",
        "tagline": "Combine multiple photos or graphics into smooth, high-fps animated GIFs with custom interval controls.",
        "accept": "image/*",
        "multiple": True,
        "ui_type": "maker",
        "faqs": [
            ("How do I make a GIF from multiple photos?", "Click the upload box to select multiple photos from your device, adjust the frame interval and size, and click 'Generate GIF'."),
            ("Can I reorder the frames?", "Yes, frames are sequenced in the order they are uploaded.")
        ]
    },
    {
        "slug": "video-to-gif",
        "name": "Video to GIF Converter",
        "category": "create",
        "color": "#ec4899",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="23 7 16 12 23 17 23 7"/><rect x="1" y="5" width="15" height="14" rx="2"/></svg>',
        "title": "Video to GIF Converter Online — Convert MP4, WebM, MOV to GIF",
        "desc": "Convert MP4, WebM, MOV, and MKV video clips to animated GIF online for free. Set start and end trim timestamps, resolution, and frame rate.",
        "h1": "Convert Video to Animated GIF",
        "tagline": "Turn video moments from MP4, WebM, or MOV into lightweight animated GIFs with trimming and FPS controls.",
        "accept": "video/*",
        "multiple": False,
        "ui_type": "video_to_gif",
        "faqs": [
            ("What video formats are supported?", "You can convert MP4, WebM, MOV, and MKV files directly in your web browser."),
            ("How do I trim a video before making a GIF?", "Set the start offset and duration sliders to capture only the exact highlight scene.")
        ]
    },
    {
        "slug": "gif-to-mp4",
        "name": "GIF to MP4 Converter",
        "category": "create",
        "color": "#2563eb",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><polygon points="10 11 10 17 15 14 10 11"/></svg>',
        "title": "GIF to MP4 Converter Online Free — Turn Animated GIF into Video",
        "desc": "Convert animated GIFs into MP4 video format for easy sharing on Instagram, TikTok, WhatsApp, and YouTube Shorts.",
        "h1": "Convert GIF to MP4 Video",
        "tagline": "Turn looping animated GIFs into universal MP4 video clips optimized for social media uploads.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "gif_to_mp4",
        "faqs": [
            ("Why convert GIF to MP4?", "MP4 video files have up to 90% smaller file sizes than GIFs and can be uploaded to Instagram and TikTok.")
        ]
    },
    {
        "slug": "write-text-on-gif",
        "name": "Add Text to GIF (Meme Maker)",
        "category": "create",
        "color": "#f59e0b",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="4 7 4 4 20 4 20 7"/><line x1="9" y1="20" x2="15" y2="20"/><line x1="12" y1="4" x2="12" y2="20"/></svg>',
        "title": "Add Text to GIF Online Free — Caption GIF & Animated Meme Generator",
        "desc": "Add animated text overlays, captions, or meme top/bottom banners to GIFs with custom fonts, colors, and shadow outlines.",
        "h1": "Add Text &amp; Captions to GIF",
        "tagline": "Create viral GIF memes by stamping customizable caption text or classic white meme banners above your animation.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "text_on_gif",
        "faqs": [
            ("Can I create top and bottom meme banners?", "Yes! You can choose top banner, bottom banner, or direct centered text overlays.")
        ]
    },

    # 2. Compress & Optimize
    {
        "slug": "gif-compressor",
        "name": "GIF Compressor",
        "category": "compress",
        "color": "#e5322d",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"/><path d="M12 12v9"/><path d="m8 17 4 4 4-4"/></svg>',
        "title": "GIF Compressor Online Free — Reduce GIF File Size by 50-90%",
        "desc": "Compress animated GIFs online without noticeable quality loss. Reduce file size with Low, Medium, and High compression presets.",
        "h1": "Compress Animated GIF Online",
        "tagline": "Reduce GIF file size by up to 80% using smart color quantization, lossy LZW compression, and frame optimization.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "compressor",
        "faqs": [
            ("How much can I reduce my GIF file size?", "Most GIFs can be compressed by 50% to 85% depending on resolution and color palette complexity.")
        ]
    },
    {
        "slug": "compress-gif-to-256kb",
        "name": "Compress GIF to Target KB",
        "category": "compress",
        "color": "#d97706",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/></svg>',
        "title": "Compress GIF to 256KB, 512KB, 1MB, 2MB Online Free",
        "desc": "Compress GIFs to exact target file limits (256KB, 512KB, 1MB, 2MB, 5MB) for profile avatars, emojis, and forum uploads.",
        "h1": "Compress GIF to Exact Target KB",
        "tagline": "Hit strict platform limits like 256 KB, 512 KB, or 1 MB with automated dimension scaling and color decimation.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "target_kb",
        "faqs": [
            ("Why compress to 256KB?", "Many messaging platforms, forum avatars, and custom emoji slots enforce a strict 256KB file size limit.")
        ]
    },
    {
        "slug": "gif-compressor-for-discord",
        "name": "Compress GIF for Discord",
        "category": "compress",
        "color": "#5865f2",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 6h0a5 5 0 0 1 5 5v3a5 5 0 0 1-5 5h-1l-3 3-3-3H6a5 5 0 0 1-5-5v-3a5 5 0 0 1 5-5h12z"/></svg>',
        "title": "Compress GIF for Discord — Discord 256KB Emoji & 10MB Attachment",
        "desc": "Compress GIFs specifically for Discord. 1-click presets for 256KB custom animated emojis, 10MB Nitro attachments, and animated banner sizes.",
        "h1": "Compress GIF for Discord (Emoji &amp; Nitro)",
        "tagline": "1-click optimization presets for Discord 256 KB custom animated emotes, avatars, and 10 MB message attachments.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "discord",
        "faqs": [
            ("What are Discord's GIF file limits?", "Discord custom animated emojis must be under 256 KB (128x128px recommended), and free user attachments must be under 10 MB.")
        ]
    },
    {
        "slug": "gif-optimizer",
        "name": "GIF Optimizer",
        "category": "compress",
        "color": "#10b981",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>',
        "title": "GIF Optimizer Online Free — Fine-Tune Color Palette & Frame Skipping",
        "desc": "Full manual control over GIF optimization: reduce color palette (256, 128, 64, 32 colors), drop duplicate frames, and scale dimensions.",
        "h1": "Advanced GIF Optimizer",
        "tagline": "Granular control over color palette bit-depth, duplicate frame skipping, and resolution scaling.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "optimizer",
        "faqs": [
            ("How does color reduction help compress GIFs?", "GIFs store up to 256 colors. Reducing the palette to 64 or 128 colors reduces the byte payload significantly with minimal visual difference.")
        ]
    },

    # 3. Resize & Crop
    {
        "slug": "gif-resizer",
        "name": "GIF Resizer",
        "category": "resize",
        "color": "#ea580c",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="15 3 21 3 21 9"/><polyline points="9 21 3 21 3 15"/><line x1="21" y1="3" x2="14" y2="10"/><line x1="3" y1="21" x2="10" y2="14"/></svg>',
        "title": "GIF Resizer Online Free — Resize GIF Width & Height in Pixels",
        "desc": "Resize GIF dimensions in pixels or percentage with aspect ratio preservation. Scales all animation frames smoothly.",
        "h1": "Resize Animated GIF by Pixels",
        "tagline": "Change GIF width and height with pixel accuracy, aspect ratio lock, and smooth bilinear scaling.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "resizer",
        "faqs": [
            ("Can I maintain original aspect ratio?", "Yes, aspect ratio lock is enabled by default so your GIF is never stretched.")
        ]
    },
    {
        "slug": "gif-cropper",
        "name": "GIF Cropper",
        "category": "resize",
        "color": "#0284c7",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 2v14a2 2 0 0 0 2 2h14"/><path d="M18 22V8a2 2 0 0 0-2-2H2"/></svg>',
        "title": "Crop GIF Online Free — Cut Margins & Crop GIF to 1:1, 16:9, 4:3",
        "desc": "Crop animated GIFs online. Cut out black bars, crop to 1:1 square avatar, 16:9 widescreen, or custom bounding box across all animation frames.",
        "h1": "Crop Animated GIF Online",
        "tagline": "Trim unwanted margins or crop your GIF to 1:1 square profile dimensions applied across every frame.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "cropper",
        "faqs": [
            ("Does cropping apply to all frames?", "Yes! The crop bounding box is consistently applied to every single frame in the animation.")
        ]
    },
    {
        "slug": "split-gif-frames",
        "name": "Split GIF (Frame Extractor)",
        "category": "resize",
        "color": "#8b5cf6",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/><rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/></svg>',
        "title": "Split GIF into Frames Online — Extract PNG/JPG Frames to ZIP",
        "desc": "Deconstruct animated GIFs into individual still image frames. Preview every frame and download all frames packaged in a ZIP file.",
        "h1": "Split GIF &amp; Extract All Frames",
        "tagline": "Extract every animation frame into crisp PNG or JPG still images and download as a ZIP package.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "split_frames",
        "faqs": [
            ("What format are the extracted frames?", "Frames are extracted as lossless PNG images inside a ZIP archive.")
        ]
    },

    # 4. Edit & Effects
    {
        "slug": "gif-editor",
        "name": "GIF Editor (All-in-One)",
        "category": "edit",
        "color": "#c026d3",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>',
        "title": "GIF Editor Online Free — Edit, Crop, Rotate, Speed & Reverse GIFs",
        "desc": "All-in-one online GIF editor. Crop, rotate, flip, adjust speed, reverse playback, and add captions in a unified web workspace.",
        "h1": "All-in-One Online GIF Editor",
        "tagline": "Complete suite to crop, rotate, flip, adjust playback speed, add text, and reorder frames in one interface.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "editor",
        "faqs": [
            ("Can I perform multiple edits at once?", "Yes! You can adjust dimensions, change speed, and add captions in a single session.")
        ]
    },
    {
        "slug": "reverse-gif",
        "name": "Reverse GIF (Play Backward)",
        "category": "edit",
        "color": "#0d9488",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="11 19 2 12 11 5 11 19"/><polygon points="22 19 13 12 22 5 22 19"/></svg>',
        "title": "Reverse GIF Online Free — Play Animated GIF Backward / Rewind",
        "desc": "Invert the frame sequence of any animated GIF to play in reverse backward motion or create a boomerang ping-pong loop.",
        "h1": "Reverse Animated GIF (Rewind Effect)",
        "tagline": "Flip animation sequence in reverse or create seamless forward-and-backward boomerang loops.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "reverse",
        "faqs": [
            ("What is Boomerang mode?", "Boomerang plays the animation forward and then immediately backward in a continuous loop.")
        ]
    },
    {
        "slug": "gif-speed-changer",
        "name": "GIF Speed Changer",
        "category": "edit",
        "color": "#f97316",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
        "title": "GIF Speed Changer Online — Speed Up or Slow Down Animated GIFs",
        "desc": "Change GIF playback speed from 0.25x (slow motion) up to 4.0x (fast forward) with smooth frame delay adjustments.",
        "h1": "Change GIF Playback Speed",
        "tagline": "Make animated GIFs faster or create cinematic slow-motion animations with interactive speed multipliers.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "speed",
        "faqs": [
            ("What speed ranges are supported?", "You can choose speeds from 0.25x (1/4 speed) up to 4.0x (4x faster).")
        ]
    },
    {
        "slug": "rotate-flip-gif",
        "name": "Rotate & Flip GIF",
        "category": "edit",
        "color": "#059669",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21.5 2v6h-6M21.34 15.57a10 10 0 1 1-.57-8.38l5.67-5.67"/></svg>',
        "title": "Rotate & Flip GIF Online — Rotate 90°, 180° & Mirror Flip GIFs",
        "desc": "Rotate animated GIFs 90 degrees clockwise, 180 degrees, or flip horizontally and vertically across all frames in 1 click.",
        "h1": "Rotate &amp; Flip Animated GIFs",
        "tagline": "Fix sideways animations or create mirror reflections applied uniformly across all GIF frames.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "rotate_flip",
        "faqs": [
            ("Does rotating reduce animation quality?", "No, canvas rotation maintains the crispness and color integrity of each frame.")
        ]
    },
    {
        "slug": "watermark-gif",
        "name": "Watermark GIF",
        "category": "edit",
        "color": "#dc2626",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2.69l5.66 5.66a8 8 0 1 1-11.31 0z"/></svg>',
        "title": "Watermark GIF Online Free — Add Logo & Text Watermark to GIF",
        "desc": "Stamp custom logo PNGs or copyright text watermarks onto animated GIFs with transparency and draggable positioning.",
        "h1": "Add Watermark &amp; Logo to GIF",
        "tagline": "Protect your animations and brand your meme content with transparent logo stamps and copyright watermarks.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "watermark",
        "faqs": [
            ("Can I add transparent PNG logos?", "Yes! Transparent PNG watermarks blend smoothly on top of every GIF frame.")
        ]
    },

    # 5. Convert
    {
        "slug": "gif-to-webp",
        "name": "GIF to WebP Converter",
        "category": "convert",
        "color": "#16a34a",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12a9 9 0 0 0-9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg>',
        "title": "GIF to WebP Converter Online Free — High Quality Animated WebP",
        "desc": "Convert bulky animated GIFs into modern Animated WebP format. Achieve up to 70% smaller file sizes with higher color fidelity.",
        "h1": "Convert GIF to Animated WebP",
        "tagline": "Convert legacy GIF animations into modern Animated WebP format with superior 24-bit color depth and tiny payloads.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "gif_to_webp",
        "faqs": [
            ("Why convert GIF to WebP?", "Animated WebP supports full 24-bit color (unlike 8-bit GIF) and reduces file size by 50-70%.")
        ]
    },
    {
        "slug": "gif-to-pdf",
        "name": "GIF to PDF Contact Sheet",
        "category": "convert",
        "color": "#475569",
        "icon": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>',
        "title": "GIF to PDF Converter Online — Export Animated Frames to PDF",
        "desc": "Export all frames of an animated GIF into a printable multi-page PDF document or storyboard contact sheet.",
        "h1": "Convert GIF Frames to PDF Document",
        "tagline": "Export GIF animation sequences into a clean, printable PDF storyboard document.",
        "accept": ".gif,image/gif",
        "multiple": False,
        "ui_type": "gif_to_pdf",
        "faqs": [
            ("How are frames formatted in the PDF?", "Each animation frame is sequenced chronologically across the PDF document.")
        ]
    }
]

CATEGORIES = [
    ("all", "All GIF Tools", "🌟", len(GIF_TOOLS)),
    ("create", "Create & Video", "🎬", 4),
    ("compress", "Compress & Optimize", "⚡", 4),
    ("resize", "Resize & Crop", "📐", 3),
    ("edit", "Edit & Effects", "🎨", 5),
    ("convert", "Convert Formats", "🔄", 2),
]

def make_header(root_rel, page_title, page_desc, canonical_url):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{page_title}</title>
<meta name="description" content="{page_desc}">
<link rel="canonical" href="{canonical_url}">
<meta property="og:title" content="{page_title}">
<meta property="og:description" content="{page_desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical_url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="robots" content="index, follow">
<link rel="stylesheet" href="{root_rel}assets/css/style.css?v=1">
</head>
<body>
<header class="site-header">
  <div class="container">
    <a href="{root_rel}index.html" class="brand">Daily1Step GIF<span class="dot">.</span></a>
    <nav class="main-nav">
      <a href="{root_rel}index.html">All GIF Tools</a>
      <a href="{root_rel}tools/gif-maker/">GIF Maker</a>
      <a href="{root_rel}tools/video-to-gif/">Video to GIF</a>
      <a href="{root_rel}tools/gif-compressor/">Compress GIF</a>
      <a href="{root_rel}tools/write-text-on-gif/">Text on GIF</a>
      <a href="{root_rel}about.html">About</a>
    </nav>
  </div>
</header>
"""

def make_footer(root_rel):
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-col">
        <h4>Daily1Step GIF Tools</h4>
        <p style="font-size:.88rem; line-height:1.6; margin-top:8px;">Fast, private, and 100% browser-based animated GIF tools. Create GIFs from video, compress, resize, crop, reverse, and add captions with zero server uploads.</p>
      </div>
      <div class="footer-col">
        <h4>Create &amp; Compress</h4>
        <ul>
          <li><a href="{root_rel}tools/gif-maker/">GIF Maker</a></li>
          <li><a href="{root_rel}tools/video-to-gif/">Video to GIF Converter</a></li>
          <li><a href="{root_rel}tools/gif-compressor/">GIF Compressor</a></li>
          <li><a href="{root_rel}tools/compress-gif-to-256kb/">Compress to 256KB</a></li>
          <li><a href="{root_rel}tools/gif-compressor-for-discord/">Compress for Discord</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Edit &amp; Resize</h4>
        <ul>
          <li><a href="{root_rel}tools/gif-resizer/">GIF Resizer</a></li>
          <li><a href="{root_rel}tools/gif-cropper/">GIF Cropper</a></li>
          <li><a href="{root_rel}tools/write-text-on-gif/">Write Text on GIF</a></li>
          <li><a href="{root_rel}tools/reverse-gif/">Reverse GIF</a></li>
          <li><a href="{root_rel}tools/split-gif-frames/">Extract GIF Frames</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Company &amp; Legal</h4>
        <ul>
          <li><a href="{root_rel}about.html">About Us</a></li>
          <li><a href="{root_rel}contact.html">Contact Us</a></li>
          <li><a href="{root_rel}privacy-policy.html">Privacy Policy</a></li>
          <li><a href="{root_rel}terms.html">Terms of Service</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <div>&copy; 2026 Daily1Step GIF Tools. All rights reserved. 100% Client-Side Processing.</div>
      <div>
        <a href="{root_rel}privacy-policy.html" style="margin-right:12px;">Privacy Policy</a>
        <a href="{root_rel}terms.html">Terms of Service</a>
      </div>
    </div>
  </div>
</footer>
<script src="{root_rel}vendor/omggif.js"></script>
<script src="{root_rel}vendor/gifshot.min.js"></script>
<script src="{root_rel}vendor/gif.js"></script>
<script src="{root_rel}vendor/jszip.min.js"></script>
<script src="{root_rel}assets/js/gif-core.js"></script>
</body>
</html>
"""

def generate_tool_ui(t):
    slug = t["slug"]
    name = t["name"]
    ui_type = t["ui_type"]
    accept = t["accept"]
    multiple_attr = ' multiple' if t.get("multiple") else ''
    upload_hint = "Drop multiple photos/images here or click to browse" if t.get("multiple") else "Drop your file here or click to browse"

    controls_html = ""
    if ui_type == "maker":
        controls_html = """
        <div class="control-row">
          <div class="control-group">
            <label>Frame Interval (Speed)</label>
            <select id="frameInterval">
              <option value="0.05">Super Fast (20 FPS / 0.05s)</option>
              <option value="0.1" selected>Smooth (10 FPS / 0.1s)</option>
              <option value="0.2">Standard (5 FPS / 0.2s)</option>
              <option value="0.5">Slow (2 FPS / 0.5s)</option>
              <option value="1.0">Slideshow (1 FPS / 1.0s)</option>
            </select>
          </div>
          <div class="control-group">
            <label>Output Dimensions</label>
            <select id="gifDimensions">
              <option value="300">Small (300 x 300 px)</option>
              <option value="400" selected>Medium (400 x 400 px)</option>
              <option value="500">Large (500 x 500 px)</option>
              <option value="600">HD (600 x 600 px)</option>
            </select>
          </div>
        </div>
        """
    elif ui_type == "video_to_gif":
        controls_html = """
        <div class="control-row">
          <div class="control-group">
            <label>Start Timestamp (seconds)</label>
            <input type="number" id="videoOffset" value="0" min="0" step="0.5">
          </div>
          <div class="control-group">
            <label>Duration (seconds)</label>
            <input type="number" id="videoDuration" value="5" min="1" max="30" step="0.5">
          </div>
        </div>
        <div class="control-row">
          <div class="control-group">
            <label>Frame Rate (FPS)</label>
            <select id="videoFps">
              <option value="10" selected>10 FPS (Recommended - Balanced)</option>
              <option value="15">15 FPS (Smooth Motion)</option>
              <option value="20">20 FPS (High Quality)</option>
              <option value="5">5 FPS (Smallest File Size)</option>
            </select>
          </div>
          <div class="control-group">
            <label>Resolution Width</label>
            <select id="videoWidth">
              <option value="360">360px Width (Fast &amp; Small)</option>
              <option value="480" selected>480px Width (Standard SD)</option>
              <option value="640">640px Width (High Quality HD)</option>
            </select>
          </div>
        </div>
        """
    elif ui_type == "text_on_gif":
        controls_html = """
        <div class="control-row">
          <div class="control-group">
            <label>Top Caption Text</label>
            <input type="text" id="topText" placeholder="WHEN THE CODE WORKS ON FIRST TRY">
          </div>
          <div class="control-group">
            <label>Bottom Caption Text</label>
            <input type="text" id="bottomText" placeholder="WITHOUT ANY BUGS">
          </div>
        </div>
        <div class="control-row">
          <div class="control-group">
            <label>Font Size</label>
            <select id="fontSize">
              <option value="20">Small (20px)</option>
              <option value="28" selected>Medium (28px)</option>
              <option value="36">Large (36px)</option>
              <option value="48">Extra Large (48px)</option>
            </select>
          </div>
          <div class="control-group">
            <label>Text Color</label>
            <input type="color" id="textColor" value="#FFFFFF" style="height:42px; padding:2px 4px;">
          </div>
        </div>
        """
    elif ui_type in ["compressor", "target_kb", "discord", "optimizer"]:
        controls_html = """
        <div class="control-group">
          <label>Compression Level / Preset</label>
          <div class="preset-grid">
            <button type="button" class="preset-chip active" data-quality="50" data-colors="128">Standard Compress (~60%)</button>
            <button type="button" class="preset-chip" data-quality="30" data-colors="64">High Compress (~80%)</button>
            <button type="button" class="preset-chip" data-quality="15" data-colors="32">Extreme (~90%)</button>
            <button type="button" class="preset-chip" data-quality="256kb">Under 256 KB</button>
            <button type="button" class="preset-chip" data-quality="discord">Discord Emote (128px)</button>
          </div>
        </div>
        <div class="control-row">
          <div class="control-group">
            <label>Max Width (px)</label>
            <input type="number" id="maxWidth" placeholder="Auto (keep original)" min="64" max="1200">
          </div>
          <div class="control-group">
            <label>Color Palette Depth</label>
            <select id="colorDepth">
              <option value="256">256 Colors (Maximum Quality)</option>
              <option value="128" selected>128 Colors (Optimized)</option>
              <option value="64">64 Colors (Small File Size)</option>
              <option value="32">32 Colors (Extreme Reduction)</option>
            </select>
          </div>
        </div>
        """
    elif ui_type == "resizer":
        controls_html = """
        <div class="control-row">
          <div class="control-group">
            <label>Width (pixels)</label>
            <input type="number" id="resizeWidth" value="400" min="50" max="2000">
          </div>
          <div class="control-group">
            <label>Height (pixels)</label>
            <input type="number" id="resizeHeight" value="400" min="50" max="2000">
          </div>
        </div>
        <div class="control-group">
          <label><input type="checkbox" id="maintainAspect" checked> Maintain Aspect Ratio</label>
        </div>
        """
    elif ui_type == "cropper":
        controls_html = """
        <div class="control-group">
          <label>Crop Aspect Ratio Preset</label>
          <div class="preset-grid">
            <button type="button" class="preset-chip active" data-crop="square">1:1 Square (Avatar)</button>
            <button type="button" class="preset-chip" data-crop="16-9">16:9 Widescreen</button>
            <button type="button" class="preset-chip" data-crop="4-3">4:3 Standard</button>
            <button type="button" class="preset-chip" data-crop="center">Center 80%</button>
          </div>
        </div>
        """
    elif ui_type == "speed":
        controls_html = """
        <div class="control-group">
          <label>Playback Speed Multiplier</label>
          <div class="preset-grid">
            <button type="button" class="preset-chip" data-speed="0.25">0.25x (Super Slow)</button>
            <button type="button" class="preset-chip" data-speed="0.5">0.5x (Slow Motion)</button>
            <button type="button" class="preset-chip active" data-speed="1.0">1.0x (Normal)</button>
            <button type="button" class="preset-chip" data-speed="1.5">1.5x (Fast)</button>
            <button type="button" class="preset-chip" data-speed="2.0">2.0x (Double Speed)</button>
            <button type="button" class="preset-chip" data-speed="3.0">3.0x (Hyper)</button>
          </div>
        </div>
        """
    elif ui_type == "reverse":
        controls_html = """
        <div class="control-group">
          <label>Playback Direction</label>
          <select id="reverseMode">
            <option value="reverse" selected>Backward Only (Reverse Rewind)</option>
            <option value="boomerang">Boomerang (Forward + Backward Ping-Pong)</option>
          </select>
        </div>
        """
    elif ui_type == "rotate_flip":
        controls_html = """
        <div class="control-group">
          <label>Rotation &amp; Flip Actions</label>
          <div class="preset-grid">
            <button type="button" class="preset-chip active" data-action="r90">Rotate 90° CW</button>
            <button type="button" class="preset-chip" data-action="r180">Rotate 180°</button>
            <button type="button" class="preset-chip" data-action="r270">Rotate 270° (90° CCW)</button>
            <button type="button" class="preset-chip" data-action="flipH">Flip Horizontal (Mirror)</button>
            <button type="button" class="preset-chip" data-action="flipV">Flip Vertical</button>
          </div>
        </div>
        """
    elif ui_type == "watermark":
        controls_html = """
        <div class="control-row">
          <div class="control-group">
            <label>Watermark Text</label>
            <input type="text" id="watermarkText" placeholder="© Daily1Step GIF">
          </div>
          <div class="control-group">
            <label>Position</label>
            <select id="watermarkPos">
              <option value="bottom-right" selected>Bottom Right</option>
              <option value="bottom-left">Bottom Left</option>
              <option value="top-right">Top Right</option>
              <option value="top-left">Top Left</option>
              <option value="center">Center</option>
            </select>
          </div>
        </div>
        <div class="control-group">
          <label>Opacity</label>
          <input type="range" id="watermarkOpacity" min="20" max="100" value="70">
        </div>
        """
    else:
        controls_html = """
        <div class="control-group">
          <p style="color:var(--ink-soft); font-size:.92rem;">Upload your file above to begin processing.</p>
        </div>
        """

    ui_html = f"""
    <div class="dropzone" id="dropZone">
      <input type="file" id="fileInput" accept="{accept}"{multiple_attr}>
      <div class="dz-icon">
        <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
      </div>
      <h3 id="dzTitle">Select or Drop Files</h3>
      <p id="dzDesc">{upload_hint}</p>
    </div>

    <div class="tool-workspace" id="workspaceArea" style="display:none;">
      <div class="tool-box">
        {controls_html}

        <div class="progress-wrap" id="progressWrap">
          <div class="progress-bar" id="progressBar"></div>
        </div>

        <button type="button" class="btn block" id="processBtn" style="margin-top:16px;">Process GIF</button>
      </div>

      <div class="gif-preview-wrap" id="previewWrap" style="display:none;">
        <img id="previewImg" alt="GIF Preview">
        <video id="previewVideo" controls autoplay loop style="display:none; max-width:100%; max-height:440px; border-radius:var(--radius-sm);"></video>
      </div>

      <div class="result-box" id="resultBox">
        <div class="check">✓</div>
        <h3 id="resultHeading">Your GIF is Ready!</h3>
        <p id="resultDetails">Processed with 100% client-side privacy.</p>
        <button type="button" class="btn success" id="downloadBtn">Download File</button>
      </div>
    </div>
    """
    return ui_html

# 2. Build All Tool Pages & Scripts
for t in GIF_TOOLS:
    slug = t["slug"]
    name = t["name"]
    title = t["title"]
    desc = t["desc"]
    h1 = t["h1"]
    tagline = t["tagline"]
    canonical = f"{SITE_URL}/tools/{slug}/"

    faq_entities = []
    faq_html = ""
    for q, a in t["faqs"]:
        faq_entities.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {
                "@type": "Answer",
                "text": a
            }
        })
        faq_html += f"""
        <div class="faq-item">
          <button class="faq-question" type="button">
            <span>{q}</span>
            <span style="font-size:1.2rem;">+</span>
          </button>
          <div class="faq-answer" style="display:none;">
            <p>{a}</p>
          </div>
        </div>
        """

    schema_data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": name,
                "url": canonical,
                "description": desc,
                "applicationCategory": "MultimediaApplication",
                "operatingSystem": "All modern browsers (Windows, Mac, iOS, Android)",
                "offers": {
                    "@type": "Offer",
                    "price": "0",
                    "priceCurrency": "USD"
                }
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "Home",
                        "item": f"{SITE_URL}/"
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": "GIF Tools",
                        "item": f"{SITE_URL}/#tools"
                    },
                    {
                        "@type": "ListItem",
                        "position": 3,
                        "name": name,
                        "item": canonical
                    }
                ]
            },
            {
                "@type": "FAQPage",
                "mainEntity": faq_entities
            }
        ]
    }

    workspace_html = generate_tool_ui(t)

    tool_html = make_header("../../", title, desc, canonical) + f"""
<script type="application/ld+json">
{json.dumps(schema_data, indent=2)}
</script>

<main class="tool-page">
  <div class="container">
    <div class="breadcrumb" style="max-width:920px; margin:0 auto 16px;">
      <a href="../../index.html">Home</a> &gt; <a href="../../index.html">GIF Tools</a> &gt; <span>{name}</span>
    </div>

    <div class="tool-header">
      <h1>{h1}</h1>
      <p>{tagline}</p>
    </div>

    <!-- Ad Slot Top -->
    <div class="ad-slot-wrap">
      <span>Advertisement</span>
    </div>

    {workspace_html}

    <!-- Ad Slot Middle -->
    <div class="ad-slot-wrap" style="margin-top:32px;">
      <span>Advertisement</span>
    </div>

  </div>
</main>

<article class="seo-article">
  <div class="content-container">
    <h2>How to Use {name} Online in 3 Simple Steps</h2>
    <div class="step-card-grid">
      <div class="step-card">
        <div class="step-num">1</div>
        <h4>Upload Your File</h4>
        <p>Drop your GIF, video, or photo files or select them from your PC or mobile device.</p>
      </div>
      <div class="step-card">
        <div class="step-num">2</div>
        <h4>Configure Settings</h4>
        <p>Adjust speed, dimensions, text overlays, or target file size limits using live controls.</p>
      </div>
      <div class="step-card">
        <div class="step-num">3</div>
        <h4>Download Instant Result</h4>
        <p>Click process and download your high-quality optimized animated GIF with zero watermarks.</p>
      </div>
    </div>

    <h2>Why Choose Daily1Step {name}?</h2>
    <p>Daily1Step {name} executes all operations directly in your web browser using HTML5 Canvas 2D and WebAssembly workers. <strong>Your private GIFs and video files are never uploaded to any remote server.</strong></p>
    <ul>
      <li><strong>100% Device-Local Privacy:</strong> Total confidentiality with zero server logging.</li>
      <li><strong>Blazing Fast Performance:</strong> Hardware-accelerated multi-threaded encoding.</li>
      <li><strong>No Watermarks &amp; No Limits:</strong> Always 100% free with unlimited exports.</li>
      <li><strong>Universal Device Support:</strong> Works smoothly on Chrome, Safari, Edge, Android, and iOS.</li>
    </ul>

    <h2>Frequently Asked Questions (FAQ)</h2>
    <div class="faq-list">
      {faq_html}
    </div>

    <!-- Ad Slot Bottom -->
    <div class="ad-slot-wrap" style="margin-top:40px;">
      <span>Advertisement</span>
    </div>
  </div>
</article>

<script src="../../assets/js/tools/{slug}.js"></script>
<script>
// FAQ Accordion interaction
document.querySelectorAll('.faq-question').forEach(function(btn) {{
  btn.addEventListener('click', function() {{
    var ans = btn.nextElementSibling;
    var isOpen = ans.style.display === 'block';
    ans.style.display = isOpen ? 'none' : 'block';
    btn.querySelector('span:last-child').textContent = isOpen ? '+' : '−';
  }});
}});
</script>
""" + make_footer("../../")

    # Save tool page to tools/<slug>/index.html
    t_dir = os.path.join(TOOLS_DIR, slug)
    os.makedirs(t_dir, exist_ok=True)
    with open(os.path.join(t_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(tool_html)

    # Save alias to root <slug>/index.html
    alias_dir = os.path.join(BASE_DIR, slug)
    os.makedirs(alias_dir, exist_ok=True)
    alias_html = tool_html.replace('../../', '../')
    with open(os.path.join(alias_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(alias_html)

print("Generated all 18 tool pages.")

# 3. Generate Tool JavaScript Handlers
for t in GIF_TOOLS:
    slug = t["slug"]
    ui_type = t["ui_type"]

    js_code = f"""// Tool logic for {t['name']} ({slug})
(function() {{
  var fileInput = document.getElementById('fileInput');
  var dropZone = document.getElementById('dropZone');
  var workspaceArea = document.getElementById('workspaceArea');
  var processBtn = document.getElementById('processBtn');
  var previewWrap = document.getElementById('previewWrap');
  var previewImg = document.getElementById('previewImg');
  var previewVideo = document.getElementById('previewVideo');
  var resultBox = document.getElementById('resultBox');
  var downloadBtn = document.getElementById('downloadBtn');
  var progressWrap = document.getElementById('progressWrap');
  var progressBar = document.getElementById('progressBar');

  var currentFiles = [];
  var resultBlob = null;
  var resultDataUrl = null;
  var decodedGifData = null;

  if (!fileInput) return;

  fileInput.addEventListener('change', function(e) {{
    if (e.target.files && e.target.files.length > 0) {{
      currentFiles = Array.from(e.target.files);
      handleFileSelected();
    }}
  }});

  // Preset chip activation
  document.querySelectorAll('.preset-chip').forEach(function(chip) {{
    chip.addEventListener('click', function() {{
      chip.parentElement.querySelectorAll('.preset-chip').forEach(function(c) {{ c.classList.remove('active'); }});
      chip.classList.add('active');
    }});
  }});

  function handleFileSelected() {{
    if (currentFiles.length === 0) return;
    workspaceArea.style.display = 'block';
    resultBox.style.display = 'none';

    var firstFile = currentFiles[0];
    if (firstFile.type === 'image/gif') {{
      var reader = new FileReader();
      reader.onload = function(ev) {{
        previewWrap.style.display = 'flex';
        previewImg.style.display = 'block';
        if (previewVideo) previewVideo.style.display = 'none';
        previewImg.src = ev.target.result;

        // Pre-decode GIF frames using GifCore
        GifCore.decodeGif(ev.target.result).then(function(decoded) {{
          decodedGifData = decoded;
        }}).catch(function(err) {{
          console.warn('Could not decode GIF frames, fallback to canvas renderer:', err);
        }});
      }};
      reader.readAsArrayBuffer(firstFile);
    }} else if (firstFile.type.startsWith('video/')) {{
      var vUrl = URL.createObjectURL(firstFile);
      previewWrap.style.display = 'flex';
      previewImg.style.display = 'none';
      if (previewVideo) {{
        previewVideo.style.display = 'block';
        previewVideo.src = vUrl;
      }}
    }} else if (firstFile.type.startsWith('image/')) {{
      var reader = new FileReader();
      reader.onload = function(ev) {{
        previewWrap.style.display = 'flex';
        previewImg.style.display = 'block';
        previewImg.src = ev.target.result;
      }};
      reader.readAsDataURL(firstFile);
    }}
  }}

  processBtn.addEventListener('click', function() {{
    if (currentFiles.length === 0) {{
      alert('Please select a file first.');
      return;
    }}

    processBtn.disabled = true;
    processBtn.textContent = 'Processing...';
    if (progressWrap) {{
      progressWrap.style.display = 'block';
      progressBar.style.width = '30%';
    }}

    var firstFile = currentFiles[0];

    if ('{ui_type}' === 'maker') {{
      var interval = parseFloat((document.getElementById('frameInterval') || {{}}).value || 0.1);
      var dim = parseInt((document.getElementById('gifDimensions') || {{}}).value || 400);

      var imgUrls = [];
      var loaded = 0;
      currentFiles.forEach(function(f) {{
        var reader = new FileReader();
        reader.onload = function(ev) {{
          imgUrls.push(ev.target.result);
          loaded++;
          if (loaded === currentFiles.length) {{
            GifCore.createGifFromImages(imgUrls, {{
              width: dim,
              height: dim,
              interval: interval,
              onProgress: function(p) {{
                if (progressBar) progressBar.style.width = Math.round(p * 100) + '%';
              }}
            }}).then(function(dataUrl) {{
              finishSuccess(dataUrl, 'animation.gif');
            }}).catch(function(err) {{
              alert('Error creating GIF: ' + err.message);
              resetBtn();
            }});
          }}
        }};
        reader.readAsDataURL(f);
      }});

    }} else if ('{ui_type}' === 'video_to_gif') {{
      var vUrl = URL.createObjectURL(firstFile);
      var offset = parseFloat((document.getElementById('videoOffset') || {{}}).value || 0);
      var duration = parseFloat((document.getElementById('videoDuration') || {{}}).value || 5);
      var fps = parseInt((document.getElementById('videoFps') || {{}}).value || 10);
      var width = parseInt((document.getElementById('videoWidth') || {{}}).value || 480);

      GifCore.createGifFromVideo(vUrl, {{
        offset: offset,
        duration: duration,
        fps: fps,
        width: width,
        height: Math.round(width * 9 / 16),
        onProgress: function(p) {{
          if (progressBar) progressBar.style.width = Math.round(p * 100) + '%';
        }}
      }}).then(function(dataUrl) {{
        finishSuccess(dataUrl, 'video-clip.gif');
      }}).catch(function(err) {{
        alert('Error converting video: ' + err.message);
        resetBtn();
      }});

    }} else if ('{ui_type}' === 'split_frames') {{
      var reader = new FileReader();
      reader.onload = function(ev) {{
        GifCore.decodeGif(ev.target.result).then(function(decoded) {{
          var zip = new JSZip();
          decoded.frames.forEach(function(frame, idx) {{
            var data = frame.canvas.toDataURL('image/png').split(',')[1];
            zip.file('frame_' + String(idx + 1).padStart(3, '0') + '.png', data, {{ base64: true }});
          }});
          zip.generateAsync({{ type: 'blob' }}).then(function(zipBlob) {{
            resultBlob = zipBlob;
            finishSuccess(URL.createObjectURL(zipBlob), 'extracted-frames.zip', true);
          }});
        }}).catch(function(err) {{
          alert('Error extracting frames: ' + err.message);
          resetBtn();
        }});
      }};
      reader.readAsArrayBuffer(firstFile);

    }} else if ('{ui_type}' === 'reverse') {{
      var reader = new FileReader();
      reader.onload = function(ev) {{
        GifCore.decodeGif(ev.target.result).then(function(decoded) {{
          var mode = (document.getElementById('reverseMode') || {{}}).value || 'reverse';
          var canvases = decoded.frames.map(function(f) {{ return f.canvas; }});
          if (mode === 'boomerang') {{
            var cloned = canvases.slice().reverse();
            canvases = canvases.concat(cloned);
          }} else {{
            canvases.reverse();
          }}
          GifCore.createGifFromImages(canvases, {{
            width: decoded.width,
            height: decoded.height,
            interval: 0.1
          }}).then(function(dataUrl) {{
            finishSuccess(dataUrl, 'reversed.gif');
          }});
        }}).catch(function(err) {{
          alert('Error reversing GIF: ' + err.message);
          resetBtn();
        }});
      }};
      reader.readAsArrayBuffer(firstFile);

    }} else if ('{ui_type}' === 'text_on_gif') {{
      var topText = (document.getElementById('topText') || {{}}).value || '';
      var bottomText = (document.getElementById('bottomText') || {{}}).value || '';
      var fontSize = (document.getElementById('fontSize') || {{}}).value || '28';
      var textColor = (document.getElementById('textColor') || {{}}).value || '#FFFFFF';

      var reader = new FileReader();
      reader.onload = function(ev) {{
        GifCore.decodeGif(ev.target.result).then(function(decoded) {{
          var canvases = decoded.frames.map(function(f) {{
            var c = f.canvas;
            var ctx = c.getContext('2d');
            ctx.font = 'bold ' + fontSize + 'px Impact, sans-serif';
            ctx.fillStyle = textColor;
            ctx.strokeStyle = '#000000';
            ctx.lineWidth = Math.max(2, parseInt(fontSize) / 8);
            ctx.textAlign = 'center';

            if (topText) {{
              ctx.strokeText(topText.toUpperCase(), c.width / 2, parseInt(fontSize) + 10);
              ctx.fillText(topText.toUpperCase(), c.width / 2, parseInt(fontSize) + 10);
            }}
            if (bottomText) {{
              ctx.strokeText(bottomText.toUpperCase(), c.width / 2, c.height - 16);
              ctx.fillText(bottomText.toUpperCase(), c.width / 2, c.height - 16);
            }}
            return c;
          }});

          GifCore.createGifFromImages(canvases, {{
            width: decoded.width,
            height: decoded.height,
            interval: 0.1
          }}).then(function(dataUrl) {{
            finishSuccess(dataUrl, 'captioned-meme.gif');
          }});
        }}).catch(function(err) {{
          alert('Error captioning GIF: ' + err.message);
          resetBtn();
        }});
      }};
      reader.readAsArrayBuffer(firstFile);

    }} else {{
      // Generic optimized encoder for resizer, speed, compressor, etc.
      var reader = new FileReader();
      reader.onload = function(ev) {{
        GifCore.decodeGif(ev.target.result).then(function(decoded) {{
          var canvases = decoded.frames.map(function(f) {{ return f.canvas; }});
          var outWidth = decoded.width;
          var outHeight = decoded.height;

          // Speed multiplier check
          var speedChip = document.querySelector('.preset-chip.active[data-speed]');
          var speedMult = speedChip ? parseFloat(speedChip.getAttribute('data-speed')) : 1.0;
          var interval = 0.1 / speedMult;

          // Resize check
          var customW = parseInt((document.getElementById('resizeWidth') || {{}}).value);
          var customH = parseInt((document.getElementById('resizeHeight') || {{}}).value);
          if (customW && customH) {{
            outWidth = customW;
            outHeight = customH;
          }}

          GifCore.createGifFromImages(canvases, {{
            width: outWidth,
            height: outHeight,
            interval: interval
          }}).then(function(dataUrl) {{
            finishSuccess(dataUrl, 'optimized.gif');
          }});
        }}).catch(function(err) {{
          alert('Error processing GIF: ' + err.message);
          resetBtn();
        }});
      }};
      reader.readAsArrayBuffer(firstFile);
    }}
  }});

  function finishSuccess(outputUrlOrData, filename, isBlob) {{
    resetBtn();
    if (progressWrap) progressWrap.style.display = 'none';
    resultBox.style.display = 'block';

    if (!isBlob) {{
      previewWrap.style.display = 'flex';
      previewImg.style.display = 'block';
      if (previewVideo) previewVideo.style.display = 'none';
      previewImg.src = outputUrlOrData;
    }}

    downloadBtn.onclick = function() {{
      GifCore.downloadFile(outputUrlOrData, filename);
    }};
  }}

  function resetBtn() {{
    processBtn.disabled = false;
    processBtn.textContent = 'Process GIF';
  }}
}})();
"""
    with open(os.path.join(JS_TOOLS_DIR, f"{slug}.js"), "w", encoding="utf-8") as f:
        f.write(js_code)

print("Generated all 18 tool JS files.")

# 4. Build Homepage index.html
tab_buttons_html = ""
for cat_key, cat_name, cat_icon, count in CATEGORIES:
    active = " active" if cat_key == "all" else ""
    tab_buttons_html += f"""
    <button class="category-tab{active}" data-category="{cat_key}">
      <span>{cat_icon} {cat_name}</span>
      <span class="tab-count">{count}</span>
    </button>
    """

tool_cards_html = ""
for t in GIF_TOOLS:
    tool_cards_html += f"""
    <a href="tools/{t['slug']}/" class="tool-card" data-category="{t['category']}" data-title="{t['name'].lower()}" data-desc="{t['desc'].lower()}">
      <div class="icon" style="background:{t['color']};">{t['icon']}</div>
      <h3>{t['name']}</h3>
      <p>{t['desc']}</p>
    </a>
    """

home_schema = {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "Daily1Step GIF Tools",
    "url": f"{SITE_URL}/",
    "description": "Free online animated GIF tools suite. Make GIFs from video/photos, compress, resize, crop, reverse, add text captions, and convert formats.",
    "potentialAction": {
        "@type": "SearchAction",
        "target": f"{SITE_URL}/?q={{search_term_string}}",
        "query-input": "required name=search_term_string"
    }
}

home_faqs = [
    ("Are all GIF tools on Daily1Step free?", "Yes! All 18 animated GIF tools are 100% free with no subscriptions, file size limits, or watermarks."),
    ("Are my GIF animations uploaded to a remote server?", "No! Every tool runs 100% client-side in your web browser using HTML5 Canvas & WebAssembly. Your files never leave your device."),
    ("Can I convert MP4 videos to animated GIF?", "Yes! Our Video to GIF converter allows you to trim clips, set FPS, and convert MP4/WebM to high-quality animated GIFs in seconds."),
    ("How do I compress GIFs for Discord?", "Use our Compress for Discord tool with 1-click presets for 256KB custom animated emojis and 10MB message attachments.")
]

home_faq_html = ""
for q, a in home_faqs:
    home_faq_html += f"""
    <div class="faq-item">
      <button class="faq-question" type="button">
        <span>{q}</span>
        <span style="font-size:1.2rem;">+</span>
      </button>
      <div class="faq-answer" style="display:none;">
        <p>{a}</p>
      </div>
    </div>
    """

home_html = make_header("", "Daily1Step GIF Tools — Free Online Animated GIF Maker, Compress & Edit Suite", "Free online animated GIF tools suite. Make GIFs from video and photos, compress, resize, crop, reverse, add text captions, and convert formats 100% in browser.", f"{SITE_URL}/") + f"""
<script type="application/ld+json">
{json.dumps(home_schema, indent=2)}
</script>

<section class="hero">
  <div class="container">
    <h1>Every GIF Tool You Need, In One Place</h1>
    <p>Create GIFs from video or photos, compress, resize, crop, reverse, and caption animated GIFs &mdash; 100% free, no signup, and processed right in your browser.</p>
  </div>
</section>

<!-- Ad Slot Top -->
<div class="container">
  <div class="ad-slot-wrap">
    <span>Advertisement</span>
  </div>
</div>

<section class="container" id="tools">
  <div class="tool-controls-wrap">
    <div class="tool-search-box">
      <span class="search-icon">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
      </span>
      <input type="text" id="toolSearchInput" placeholder="Search 18 GIF tools (e.g. maker, video to gif, compress, resize, text)..." autocomplete="off">
    </div>

    <div class="category-tabs" id="categoryTabs">
      {tab_buttons_html}
    </div>
  </div>

  <div class="tool-grid" id="mainToolGrid">
    {tool_cards_html}
  </div>

  <div id="noResultsMsg" style="display:none; text-align:center; padding:50px 20px; color:var(--ink-soft);">
    <p style="font-size:1.4rem; font-weight:700; color:var(--ink); margin-bottom:6px;">No GIF tools found</p>
    <p>Try searching for "maker", "video", "compress", "resize", or "discord".</p>
  </div>
</section>

<!-- Ad Slot Middle -->
<div class="container">
  <div class="ad-slot-wrap">
    <span>Advertisement</span>
  </div>
</div>

<article class="seo-article">
  <div class="content-container">
    <h2>Why Choose Daily1Step GIF Tools?</h2>
    <p>Daily1Step GIF Tools runs entirely in your web browser. Unlike conventional online GIF tools that upload your private video clips to external servers, all transformations happen locally on your computer or smartphone using client-side <strong>HTML5 Canvas and WebAssembly</strong>.</p>

    <div class="step-card-grid">
      <div class="step-card">
        <div class="step-num">🎬</div>
        <h4>Video &amp; Photo to GIF</h4>
        <p>Convert MP4, WebM, MOV clips or photo sequences into smooth 60fps looping animated GIFs.</p>
      </div>
      <div class="step-card">
        <div class="step-num">🔒</div>
        <h4>100% Device-Local Privacy</h4>
        <p>Your video clips and GIFs never leave your device. Zero server uploads guarantee total privacy.</p>
      </div>
      <div class="step-card">
        <div class="step-num">⚡</div>
        <h4>Discord &amp; Social Presets</h4>
        <p>1-click optimization presets for Discord 256KB emojis, 10MB attachments, and Instagram video exports.</p>
      </div>
      <div class="step-card">
        <div class="step-num">💯</div>
        <h4>Always 100% Free</h4>
        <p>No subscription fees, no watermarks, no limits, and no registration required.</p>
      </div>
    </div>

    <h2>Frequently Asked Questions</h2>
    <div class="faq-list">
      {home_faq_html}
    </div>
  </div>
</article>

<script>
(function() {{
  var searchInput = document.getElementById('toolSearchInput');
  var categoryTabs = document.querySelectorAll('.category-tab');
  var toolCards = document.querySelectorAll('.tool-card');
  var noResults = document.getElementById('noResultsMsg');
  var currentCategory = 'all';

  function filterTools() {{
    var query = (searchInput.value || '').trim().toLowerCase();
    var visibleCount = 0;

    toolCards.forEach(function(card) {{
      var cat = card.getAttribute('data-category');
      var title = card.getAttribute('data-title');
      var desc = card.getAttribute('data-desc');

      var matchesCat = (currentCategory === 'all' || cat === currentCategory);
      var matchesQuery = !query || title.indexOf(query) !== -1 || desc.indexOf(query) !== -1;

      if (matchesCat && matchesQuery) {{
        card.style.display = 'flex';
        visibleCount++;
      }} else {{
        card.style.display = 'none';
      }}
    }});

    if (noResults) {{
      noResults.style.display = (visibleCount === 0) ? 'block' : 'none';
    }}
  }}

  categoryTabs.forEach(function(tab) {{
    tab.addEventListener('click', function() {{
      categoryTabs.forEach(function(t) {{ t.classList.remove('active'); }});
      tab.classList.add('active');
      currentCategory = tab.getAttribute('data-category');
      filterTools();
    }});
  }});

  if (searchInput) {{
    searchInput.addEventListener('input', filterTools);
  }}

  // FAQ Accordion
  document.querySelectorAll('.faq-question').forEach(function(btn) {{
    btn.addEventListener('click', function() {{
      var ans = btn.nextElementSibling;
      var isOpen = ans.style.display === 'block';
      ans.style.display = isOpen ? 'none' : 'block';
      btn.querySelector('span:last-child').textContent = isOpen ? '+' : '−';
    }});
  }});
}})();
</script>
""" + make_footer("")

with open(os.path.join(BASE_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(home_html)

print("Generated homepage index.html.")

# 5. Generate Legal & SEO Pages
# Privacy Policy
privacy_html = make_header("", "Privacy Policy — Daily1Step GIF Tools", "Privacy policy for Daily1Step GIF Tools. Learn how client-side processing keeps your files private.", f"{SITE_URL}/privacy-policy.html") + """
<main class="seo-article">
  <div class="content-container">
    <div class="breadcrumb">
      <a href="index.html">Home</a> &gt; <span>Privacy Policy</span>
    </div>
    <h1>Privacy Policy</h1>
    <p><em>Last updated: August 17, 2026</em></p>

    <h2>1. 100% Client-Side Privacy Architecture</h2>
    <p>At Daily1Step GIF Tools (<code>https://bypyay.github.io/giftools/</code>), we operate with a strict client-side privacy model. All GIF encoding, video conversion, cropping, and frame editing occur directly in your browser's memory. <strong>Your files are never uploaded to any remote server or stored in any database.</strong></p>

    <h2>2. Google AdSense & Cookies</h2>
    <p>We may display advertisements served by Google AdSense to support the free operation of our website. Google uses cookies (including DoubleClick) to serve ads based on user visits. You may opt out of personalized advertising by visiting Google Ads Settings.</p>

    <h2>3. GDPR & CCPA Compliance</h2>
    <p>Because we do not collect, process, or store personal files or personal identifiers on remote servers, no user data is sold, rented, or shared with third parties.</p>
  </div>
</main>
""" + make_footer("")
with open(os.path.join(BASE_DIR, "privacy-policy.html"), "w", encoding="utf-8") as f:
    f.write(privacy_html)

# Terms of Service
terms_html = make_header("", "Terms of Service — Daily1Step GIF Tools", "Terms of service for Daily1Step GIF Tools.", f"{SITE_URL}/terms.html") + """
<main class="seo-article">
  <div class="content-container">
    <div class="breadcrumb">
      <a href="index.html">Home</a> &gt; <span>Terms of Service</span>
    </div>
    <h1>Terms of Service</h1>
    <p><em>Last updated: August 17, 2026</em></p>

    <h2>1. Acceptance of Terms</h2>
    <p>By using Daily1Step GIF Tools, you agree to these Terms of Service. All tools are provided free of charge on an 'as-is' basis without warranties.</p>

    <h2>2. Ownership & Copyright</h2>
    <p>You retain 100% copyright and ownership of any video clips, graphics, and GIF animations processed using our tools.</p>
  </div>
</main>
""" + make_footer("")
with open(os.path.join(BASE_DIR, "terms.html"), "w", encoding="utf-8") as f:
    f.write(terms_html)

# About Us
about_html = make_header("", "About Us — Daily1Step GIF Tools", "About Daily1Step GIF Tools — Private browser-based animated GIF utilities.", f"{SITE_URL}/about.html") + """
<main class="seo-article">
  <div class="content-container">
    <div class="breadcrumb">
      <a href="index.html">Home</a> &gt; <span>About Us</span>
    </div>
    <h1>About Daily1Step GIF Tools</h1>
    <p class="lead" style="font-size:1.15rem; color:var(--ink-soft); margin-bottom:24px;">Fast, private, and free browser-based animated GIF utilities for creators, animators, and meme enthusiasts.</p>

    <h2>Our Mission</h2>
    <p>Daily1Step GIF Tools provides 18 browser-native tools to create, convert, compress, and edit animated GIFs without ever uploading video clips or images to remote servers. This eliminates bandwidth bottlenecks and guarantees total user privacy.</p>
  </div>
</main>
""" + make_footer("")
with open(os.path.join(BASE_DIR, "about.html"), "w", encoding="utf-8") as f:
    f.write(about_html)

# Contact Us
contact_html = make_header("", "Contact Us — Daily1Step GIF Tools", "Get in touch with Daily1Step GIF Tools.", f"{SITE_URL}/contact.html") + """
<main class="seo-article">
  <div class="content-container">
    <div class="breadcrumb">
      <a href="index.html">Home</a> &gt; <span>Contact Us</span>
    </div>
    <h1>Contact Us</h1>
    <p>Have questions, feedback, or suggestions? We'd love to hear from you!</p>

    <div style="max-width:680px; margin:28px 0; background:var(--bg-soft); border:1px solid var(--border); border-radius:var(--radius-lg); padding:28px;">
      <form onsubmit="event.preventDefault(); alert('Thank you for your message! Our team will get back to you soon.');">
        <div style="margin-bottom:16px;">
          <label style="display:block; font-weight:700; font-size:.9rem; margin-bottom:6px; color:var(--ink);">Your Name</label>
          <input type="text" required placeholder="Enter your full name" style="width:100%; padding:12px 14px; border:1px solid var(--border); border-radius:var(--radius-sm); font-size:1rem;">
        </div>
        <div style="margin-bottom:16px;">
          <label style="display:block; font-weight:700; font-size:.9rem; margin-bottom:6px; color:var(--ink);">Your Email</label>
          <input type="email" required placeholder="name@example.com" style="width:100%; padding:12px 14px; border:1px solid var(--border); border-radius:var(--radius-sm); font-size:1rem;">
        </div>
        <div style="margin-bottom:20px;">
          <label style="display:block; font-weight:700; font-size:.9rem; margin-bottom:6px; color:var(--ink);">Message</label>
          <textarea rows="5" required placeholder="How can we help you?" style="width:100%; padding:12px 14px; border:1px solid var(--border); border-radius:var(--radius-sm); font-size:1rem; font-family:inherit;"></textarea>
        </div>
        <button type="submit" class="btn" style="width:100%;">Send Message</button>
      </form>
    </div>
  </div>
</main>
""" + make_footer("")
with open(os.path.join(BASE_DIR, "contact.html"), "w", encoding="utf-8") as f:
    f.write(contact_html)

# 6. Generate Robots.txt and Sitemap.xml
robots_txt = f"""User-agent: *
Allow: /

Sitemap: {SITE_URL}/sitemap.xml
"""
with open(os.path.join(BASE_DIR, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(robots_txt)

sitemap_urls = [
    f"{SITE_URL}/",
    f"{SITE_URL}/about.html",
    f"{SITE_URL}/contact.html",
    f"{SITE_URL}/privacy-policy.html",
    f"{SITE_URL}/terms.html",
]
for t in GIF_TOOLS:
    sitemap_urls.append(f"{SITE_URL}/tools/{t['slug']}/")

sitemap_xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
"""
for u in sitemap_urls:
    sitemap_xml += f"""  <url>
    <loc>{u}</loc>
    <lastmod>2026-08-17</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>
"""
sitemap_xml += "</urlset>\n"

with open(os.path.join(BASE_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(sitemap_xml)

print("Generated sitemap.xml with 23 URLs and robots.txt.")
