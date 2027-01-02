# Publishing plan

Made by `make schedule`. Tick `[x]` what is published: your ticks are kept when new videos are added.
All times are your computer's local time.

- **Last video planned:** 1.5 Powers and roots, Sunday 17 January 2027
- **Last post planned:** Wednesday 03 February 2027
- **Still to publish:** 22 of 117 posts

## Why this order

1. **Two videos a week, always on the same days.** People and YouTube learn when to expect you.
2. **One short a day, never at the same hour as a video.** Each short brings people to its full video for
   days after it comes out.
3. **A new series starts with two videos on the same day,** so the introduction has a next video to click.
4. **LinkedIn on weekday mornings,** with the short uploaded directly, not only a link.
5. **After 4 weeks, look at YouTube Studio → Audience → "When your viewers are on YouTube"** and change the
   hours in `[publishing]` in `channel.toml`. Your own numbers are better than any general advice.

## For every video

1. Upload it to YouTube early, with visibility **Schedule** and the date below. Add the thumbnail, the subtitles
   (.srt) and the playlists.
2. Copy its link into `youtube_url` in `episode.toml` and run `make posts` for that video, so every post has the link.
3. Add an end screen with the next video and the playlist, and pin a comment with a question and the map link.
4. For each short, set **Related video** to its full video.
5. Answer comments in the first hour.

## Calendar

### Sunday 03 January 2027

- [x] **10:00 · YouTube** · Video 1.0 Introduction <!-- engmath-1.0-video-0 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/video/Arithmetic-1.0-Introduction_1080p60.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/thumbnails/youtube_1280x720.png`
  - file: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/video/Arithmetic-1.0-Introduction_1080p60.srt`
  - text: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/posts/youtube.md`
- [x] **10:30 · YouTube** · Video 1.1 Integers <!-- engmath-1.1-video-0 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/video/Arithmetic-1.1-Integers_1080p60.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/youtube_1280x720.png`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/video/Arithmetic-1.1-Integers_1080p60.srt`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/youtube.md`
- [x] **11:00 · Facebook** · Page post for 1.0 Introduction <!-- engmath-1.0-page-1 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/thumbnails/youtube_1280x720.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/posts/facebook.md (page post)`
- [x] **11:30 · Facebook** · Page post for 1.1 Integers <!-- engmath-1.1-page-1 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/youtube_1280x720.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/facebook.md (page post)`

### Monday 04 January 2027

- [x] **09:00 · LinkedIn** · Post for 1.0 Introduction <!-- engmath-1.0-linkedin-2 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/shorts/Arithmetic-1.0-short1-why-arithmetic.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/posts/linkedin.md`
- [x] **12:00 · Instagram + Facebook** · Revision map of 1.0 Introduction <!-- engmath-1.0-map-3 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/Arithmetic-1.0-map.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/posts/instagram.md (map post)`
- [x] **18:00 · YouTube Shorts + X** · Short 1 of 1.0 Introduction: why arithmetic <!-- engmath-1.0-short-4 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/shorts/Arithmetic-1.0-short1-why-arithmetic.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/posts/youtube.md (Short 1) and x.md (Post 1)`
- [x] **19:00 · TikTok** · Short 1 of 1.0 Introduction: why arithmetic <!-- engmath-1.0-tiktok-5 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/shorts/Arithmetic-1.0-short1-why-arithmetic.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/posts/tiktok.md (Short 1)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 1 of 1.0 Introduction: why arithmetic <!-- engmath-1.0-reels-6 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/shorts/Arithmetic-1.0-short1-why-arithmetic.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.0-Introduction/posts/instagram.md and facebook.md (Short 1)`

### Tuesday 05 January 2027

- [x] **09:00 · LinkedIn** · Post for 1.1 Integers <!-- engmath-1.1-linkedin-2 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short1-minus-times-minus.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/linkedin.md`
- [x] **12:00 · Instagram + Facebook** · Revision map of 1.1 Integers <!-- engmath-1.1-map-3 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/Arithmetic-1.1-map.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/instagram.md (map post)`
- [x] **18:00 · YouTube Shorts + X** · Short 1 of 1.1 Integers: minus times minus <!-- engmath-1.1-short-4 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short1-minus-times-minus.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/youtube.md (Short 1) and x.md (Post 1)`
- [x] **19:00 · TikTok** · Short 1 of 1.1 Integers: minus times minus <!-- engmath-1.1-tiktok-5 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short1-minus-times-minus.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/tiktok.md (Short 1)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 1 of 1.1 Integers: minus times minus <!-- engmath-1.1-reels-6 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short1-minus-times-minus.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/instagram.md and facebook.md (Short 1)`

### Wednesday 06 January 2027

- [x] **16:00 · YouTube** · Video 1.2 Factors and primes <!-- engmath-1.2-video-0 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/video/Arithmetic-1.2-Factors-and-primes_1080p60.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/youtube_1280x720.png`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/video/Arithmetic-1.2-Factors-and-primes_1080p60.srt`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/youtube.md`
- [x] **17:00 · Facebook** · Page post for 1.2 Factors and primes <!-- engmath-1.2-page-1 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/youtube_1280x720.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/facebook.md (page post)`
- [x] **18:00 · YouTube Shorts + X** · Short 2 of 1.1 Integers: subtract a negative <!-- engmath-1.1-short-7 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short2-subtract-a-negative.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/youtube.md (Short 2) and x.md (Post 2)`
- [x] **19:00 · TikTok** · Short 2 of 1.1 Integers: subtract a negative <!-- engmath-1.1-tiktok-8 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short2-subtract-a-negative.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/tiktok.md (Short 2)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 2 of 1.1 Integers: subtract a negative <!-- engmath-1.1-reels-9 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short2-subtract-a-negative.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/instagram.md and facebook.md (Short 2)`

### Thursday 07 January 2027

- [x] **09:00 · LinkedIn** · Post for 1.2 Factors and primes <!-- engmath-1.2-linkedin-2 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short1-prime-factors.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/linkedin.md`
- [x] **12:00 · Instagram + Facebook** · Revision map of 1.2 Factors and primes <!-- engmath-1.2-map-3 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/Arithmetic-1.2-map.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/instagram.md (map post)`
- [x] **18:00 · YouTube Shorts + X** · Short 3 of 1.1 Integers: order of operations <!-- engmath-1.1-short-10 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short3-order-of-operations.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/youtube.md (Short 3) and x.md (Post 3)`
- [x] **19:00 · TikTok** · Short 3 of 1.1 Integers: order of operations <!-- engmath-1.1-tiktok-11 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short3-order-of-operations.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/tiktok.md (Short 3)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 3 of 1.1 Integers: order of operations <!-- engmath-1.1-reels-12 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short3-order-of-operations.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/instagram.md and facebook.md (Short 3)`

### Friday 08 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 4 of 1.1 Integers: left to right <!-- engmath-1.1-short-13 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short4-left-to-right.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/youtube.md (Short 4) and x.md (Post 4)`
- [x] **19:00 · TikTok** · Short 4 of 1.1 Integers: left to right <!-- engmath-1.1-tiktok-14 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short4-left-to-right.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/tiktok.md (Short 4)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 4 of 1.1 Integers: left to right <!-- engmath-1.1-reels-15 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short4-left-to-right.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/instagram.md and facebook.md (Short 4)`

### Saturday 09 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 5 of 1.1 Integers: distributive law <!-- engmath-1.1-short-16 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short5-distributive-law.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/youtube.md (Short 5) and x.md (Post 5)`
- [x] **19:00 · TikTok** · Short 5 of 1.1 Integers: distributive law <!-- engmath-1.1-tiktok-17 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short5-distributive-law.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/tiktok.md (Short 5)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 5 of 1.1 Integers: distributive law <!-- engmath-1.1-reels-18 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short5-distributive-law.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/instagram.md and facebook.md (Short 5)`

### Sunday 10 January 2027

- [x] **10:00 · YouTube** · Video 1.3 Fractions, ratios and percentages <!-- engmath-1.3-video-0 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/video/Arithmetic-1.3-Fractions-ratios-and-percentages_1080p60.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/youtube_1280x720.png`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/video/Arithmetic-1.3-Fractions-ratios-and-percentages_1080p60.srt`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/youtube.md`
- [x] **11:00 · Facebook** · Page post for 1.3 Fractions, ratios and percentages <!-- engmath-1.3-page-1 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/youtube_1280x720.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/facebook.md (page post)`
- [x] **18:00 · YouTube Shorts + X** · Short 6 of 1.1 Integers: check the calculator <!-- engmath-1.1-short-19 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short6-check-the-calculator.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/youtube.md (Short 6) and x.md (Post 6)`
- [x] **19:00 · TikTok** · Short 6 of 1.1 Integers: check the calculator <!-- engmath-1.1-tiktok-20 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short6-check-the-calculator.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/tiktok.md (Short 6)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 6 of 1.1 Integers: check the calculator <!-- engmath-1.1-reels-21 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/shorts/Arithmetic-1.1-short6-check-the-calculator.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.1-Integers/posts/instagram.md and facebook.md (Short 6)`

### Monday 11 January 2027

- [x] **09:00 · LinkedIn** · Post for 1.3 Fractions, ratios and percentages <!-- engmath-1.3-linkedin-2 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short1-flip-the-fraction.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/linkedin.md`
- [x] **12:00 · Instagram + Facebook** · Revision map of 1.3 Fractions, ratios and percentages <!-- engmath-1.3-map-3 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/Arithmetic-1.3-map.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/instagram.md (map post)`
- [x] **18:00 · YouTube Shorts + X** · Short 1 of 1.2 Factors and primes: prime factors <!-- engmath-1.2-short-4 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short1-prime-factors.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/youtube.md (Short 1) and x.md (Post 1)`
- [x] **19:00 · TikTok** · Short 1 of 1.2 Factors and primes: prime factors <!-- engmath-1.2-tiktok-5 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short1-prime-factors.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/tiktok.md (Short 1)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 1 of 1.2 Factors and primes: prime factors <!-- engmath-1.2-reels-6 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short1-prime-factors.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/instagram.md and facebook.md (Short 1)`

### Tuesday 12 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 2 of 1.2 Factors and primes: find the primes <!-- engmath-1.2-short-7 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short2-find-the-primes.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/youtube.md (Short 2) and x.md (Post 2)`
- [x] **19:00 · TikTok** · Short 2 of 1.2 Factors and primes: find the primes <!-- engmath-1.2-tiktok-8 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short2-find-the-primes.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/tiktok.md (Short 2)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 2 of 1.2 Factors and primes: find the primes <!-- engmath-1.2-reels-9 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short2-find-the-primes.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/instagram.md and facebook.md (Short 2)`

### Wednesday 13 January 2027

- [x] **16:00 · YouTube** · Video 1.4 Decimals <!-- engmath-1.4-video-0 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/video/Arithmetic-1.4-Decimals_1080p60.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/youtube_1280x720.png`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/video/Arithmetic-1.4-Decimals_1080p60.srt`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/youtube.md`
- [x] **17:00 · Facebook** · Page post for 1.4 Decimals <!-- engmath-1.4-page-1 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/youtube_1280x720.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/facebook.md (page post)`
- [x] **18:00 · YouTube Shorts + X** · Short 3 of 1.2 Factors and primes: one is not prime <!-- engmath-1.2-short-10 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short3-one-is-not-prime.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/youtube.md (Short 3) and x.md (Post 3)`
- [x] **19:00 · TikTok** · Short 3 of 1.2 Factors and primes: one is not prime <!-- engmath-1.2-tiktok-11 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short3-one-is-not-prime.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/tiktok.md (Short 3)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 3 of 1.2 Factors and primes: one is not prime <!-- engmath-1.2-reels-12 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short3-one-is-not-prime.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/instagram.md and facebook.md (Short 3)`

### Thursday 14 January 2027

- [x] **09:00 · LinkedIn** · Post for 1.4 Decimals <!-- engmath-1.4-linkedin-2 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short1-compare-fractions.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/linkedin.md`
- [x] **12:00 · Instagram + Facebook** · Revision map of 1.4 Decimals <!-- engmath-1.4-map-3 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/Arithmetic-1.4-map.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/instagram.md (map post)`
- [x] **18:00 · YouTube Shorts + X** · Short 4 of 1.2 Factors and primes: hcf <!-- engmath-1.2-short-13 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short4-hcf.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/youtube.md (Short 4) and x.md (Post 4)`
- [x] **19:00 · TikTok** · Short 4 of 1.2 Factors and primes: hcf <!-- engmath-1.2-tiktok-14 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short4-hcf.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/tiktok.md (Short 4)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 4 of 1.2 Factors and primes: hcf <!-- engmath-1.2-reels-15 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short4-hcf.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/instagram.md and facebook.md (Short 4)`

### Friday 15 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 5 of 1.2 Factors and primes: lcm <!-- engmath-1.2-short-16 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short5-lcm.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/youtube.md (Short 5) and x.md (Post 5)`
- [x] **19:00 · TikTok** · Short 5 of 1.2 Factors and primes: lcm <!-- engmath-1.2-tiktok-17 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short5-lcm.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/tiktok.md (Short 5)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 5 of 1.2 Factors and primes: lcm <!-- engmath-1.2-reels-18 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short5-lcm.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/instagram.md and facebook.md (Short 5)`

### Saturday 16 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 6 of 1.2 Factors and primes: check hcf lcm <!-- engmath-1.2-short-19 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short6-check-hcf-lcm.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/youtube.md (Short 6) and x.md (Post 6)`
- [x] **19:00 · TikTok** · Short 6 of 1.2 Factors and primes: check hcf lcm <!-- engmath-1.2-tiktok-20 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short6-check-hcf-lcm.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/tiktok.md (Short 6)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 6 of 1.2 Factors and primes: check hcf lcm <!-- engmath-1.2-reels-21 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/shorts/Arithmetic-1.2-short6-check-hcf-lcm.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.2-Factors-and-primes/posts/instagram.md and facebook.md (Short 6)`

### Sunday 17 January 2027

- [ ] **10:00 · YouTube** · Video 1.5 Powers and roots <!-- engmath-1.5-video-0 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/video/Arithmetic-1.5-Powers-and-roots_1080p60.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/youtube_1280x720.png`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/video/Arithmetic-1.5-Powers-and-roots_1080p60.srt`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/youtube.md`
- [ ] **11:00 · Facebook** · Page post for 1.5 Powers and roots <!-- engmath-1.5-page-1 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/youtube_1280x720.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/facebook.md (page post)`
- [x] **18:00 · YouTube Shorts + X** · Short 1 of 1.3 Fractions, ratios and percentages: flip the fraction <!-- engmath-1.3-short-4 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short1-flip-the-fraction.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/youtube.md (Short 1) and x.md (Post 1)`
- [x] **19:00 · TikTok** · Short 1 of 1.3 Fractions, ratios and percentages: flip the fraction <!-- engmath-1.3-tiktok-5 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short1-flip-the-fraction.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/tiktok.md (Short 1)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 1 of 1.3 Fractions, ratios and percentages: flip the fraction <!-- engmath-1.3-reels-6 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short1-flip-the-fraction.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/instagram.md and facebook.md (Short 1)`

### Monday 18 January 2027

- [ ] **09:00 · LinkedIn** · Post for 1.5 Powers and roots <!-- engmath-1.5-linkedin-2 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short1-paper-to-the-moon.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/linkedin.md`
- [ ] **12:00 · Instagram + Facebook** · Revision map of 1.5 Powers and roots <!-- engmath-1.5-map-3 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/Arithmetic-1.5-map.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/instagram.md (map post)`
- [x] **18:00 · YouTube Shorts + X** · Short 2 of 1.3 Fractions, ratios and percentages: fraction of a fraction <!-- engmath-1.3-short-7 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short2-fraction-of-a-fraction.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/youtube.md (Short 2) and x.md (Post 2)`
- [x] **19:00 · TikTok** · Short 2 of 1.3 Fractions, ratios and percentages: fraction of a fraction <!-- engmath-1.3-tiktok-8 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short2-fraction-of-a-fraction.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/tiktok.md (Short 2)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 2 of 1.3 Fractions, ratios and percentages: fraction of a fraction <!-- engmath-1.3-reels-9 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short2-fraction-of-a-fraction.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/instagram.md and facebook.md (Short 2)`

### Tuesday 19 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 3 of 1.3 Fractions, ratios and percentages: common denominator <!-- engmath-1.3-short-10 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short3-common-denominator.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/youtube.md (Short 3) and x.md (Post 3)`
- [x] **19:00 · TikTok** · Short 3 of 1.3 Fractions, ratios and percentages: common denominator <!-- engmath-1.3-tiktok-11 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short3-common-denominator.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/tiktok.md (Short 3)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 3 of 1.3 Fractions, ratios and percentages: common denominator <!-- engmath-1.3-reels-12 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short3-common-denominator.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/instagram.md and facebook.md (Short 3)`

### Wednesday 20 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 4 of 1.3 Fractions, ratios and percentages: percent <!-- engmath-1.3-short-13 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short4-percent.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/youtube.md (Short 4) and x.md (Post 4)`
- [x] **19:00 · TikTok** · Short 4 of 1.3 Fractions, ratios and percentages: percent <!-- engmath-1.3-tiktok-14 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short4-percent.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/tiktok.md (Short 4)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 4 of 1.3 Fractions, ratios and percentages: percent <!-- engmath-1.3-reels-15 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short4-percent.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/instagram.md and facebook.md (Short 4)`

### Thursday 21 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 5 of 1.3 Fractions, ratios and percentages: concrete ratio <!-- engmath-1.3-short-16 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short5-concrete-ratio.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/youtube.md (Short 5) and x.md (Post 5)`
- [x] **19:00 · TikTok** · Short 5 of 1.3 Fractions, ratios and percentages: concrete ratio <!-- engmath-1.3-tiktok-17 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short5-concrete-ratio.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/tiktok.md (Short 5)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 5 of 1.3 Fractions, ratios and percentages: concrete ratio <!-- engmath-1.3-reels-18 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short5-concrete-ratio.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/instagram.md and facebook.md (Short 5)`

### Friday 22 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 6 of 1.3 Fractions, ratios and percentages: percent trap <!-- engmath-1.3-short-19 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short6-percent-trap.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/youtube.md (Short 6) and x.md (Post 6)`
- [x] **19:00 · TikTok** · Short 6 of 1.3 Fractions, ratios and percentages: percent trap <!-- engmath-1.3-tiktok-20 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short6-percent-trap.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/tiktok.md (Short 6)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 6 of 1.3 Fractions, ratios and percentages: percent trap <!-- engmath-1.3-reels-21 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/shorts/Arithmetic-1.3-short6-percent-trap.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.3-Fractions-ratios-and-percentages/posts/instagram.md and facebook.md (Short 6)`

### Saturday 23 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 1 of 1.4 Decimals: compare fractions <!-- engmath-1.4-short-4 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short1-compare-fractions.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/youtube.md (Short 1) and x.md (Post 1)`
- [x] **19:00 · TikTok** · Short 1 of 1.4 Decimals: compare fractions <!-- engmath-1.4-tiktok-5 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short1-compare-fractions.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/tiktok.md (Short 1)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 1 of 1.4 Decimals: compare fractions <!-- engmath-1.4-reels-6 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short1-compare-fractions.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/instagram.md and facebook.md (Short 1)`

### Sunday 24 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 2 of 1.4 Decimals: small product <!-- engmath-1.4-short-7 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short2-small-product.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/youtube.md (Short 2) and x.md (Post 2)`
- [x] **19:00 · TikTok** · Short 2 of 1.4 Decimals: small product <!-- engmath-1.4-tiktok-8 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short2-small-product.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/tiktok.md (Short 2)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 2 of 1.4 Decimals: small product <!-- engmath-1.4-reels-9 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short2-small-product.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/instagram.md and facebook.md (Short 2)`

### Monday 25 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 3 of 1.4 Decimals: why decimals repeat <!-- engmath-1.4-short-10 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short3-why-decimals-repeat.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/youtube.md (Short 3) and x.md (Post 3)`
- [x] **19:00 · TikTok** · Short 3 of 1.4 Decimals: why decimals repeat <!-- engmath-1.4-tiktok-11 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short3-why-decimals-repeat.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/tiktok.md (Short 3)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 3 of 1.4 Decimals: why decimals repeat <!-- engmath-1.4-reels-12 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short3-why-decimals-repeat.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/instagram.md and facebook.md (Short 3)`

### Tuesday 26 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 4 of 1.4 Decimals: repeating to fraction <!-- engmath-1.4-short-13 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short4-repeating-to-fraction.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/youtube.md (Short 4) and x.md (Post 4)`
- [x] **19:00 · TikTok** · Short 4 of 1.4 Decimals: repeating to fraction <!-- engmath-1.4-tiktok-14 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short4-repeating-to-fraction.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/tiktok.md (Short 4)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 4 of 1.4 Decimals: repeating to fraction <!-- engmath-1.4-reels-15 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short4-repeating-to-fraction.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/instagram.md and facebook.md (Short 4)`

### Wednesday 27 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 5 of 1.4 Decimals: nines <!-- engmath-1.4-short-16 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short5-nines.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/youtube.md (Short 5) and x.md (Post 5)`
- [x] **19:00 · TikTok** · Short 5 of 1.4 Decimals: nines <!-- engmath-1.4-tiktok-17 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short5-nines.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/tiktok.md (Short 5)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 5 of 1.4 Decimals: nines <!-- engmath-1.4-reels-18 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short5-nines.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/instagram.md and facebook.md (Short 5)`

### Thursday 28 January 2027

- [x] **18:00 · YouTube Shorts + X** · Short 6 of 1.4 Decimals: irrational <!-- engmath-1.4-short-19 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short6-irrational.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/youtube.md (Short 6) and x.md (Post 6)`
- [x] **19:00 · TikTok** · Short 6 of 1.4 Decimals: irrational <!-- engmath-1.4-tiktok-20 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short6-irrational.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/tiktok.md (Short 6)`
- [x] **20:00 · Instagram + Facebook Reels** · Short 6 of 1.4 Decimals: irrational <!-- engmath-1.4-reels-21 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/shorts/Arithmetic-1.4-short6-irrational.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.4-Decimals/posts/instagram.md and facebook.md (Short 6)`

### Friday 29 January 2027

- [ ] **18:00 · YouTube Shorts + X** · Short 1 of 1.5 Powers and roots: paper to the moon <!-- engmath-1.5-short-4 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short1-paper-to-the-moon.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/youtube.md (Short 1) and x.md (Post 1)`
- [ ] **19:00 · TikTok** · Short 1 of 1.5 Powers and roots: paper to the moon <!-- engmath-1.5-tiktok-5 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short1-paper-to-the-moon.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/tiktok.md (Short 1)`
- [ ] **20:00 · Instagram + Facebook Reels** · Short 1 of 1.5 Powers and roots: paper to the moon <!-- engmath-1.5-reels-6 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short1-paper-to-the-moon.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/instagram.md and facebook.md (Short 1)`

### Saturday 30 January 2027

- [ ] **18:00 · YouTube Shorts + X** · Short 2 of 1.5 Powers and roots: add the powers <!-- engmath-1.5-short-7 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short2-add-the-powers.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/youtube.md (Short 2) and x.md (Post 2)`
- [ ] **19:00 · TikTok** · Short 2 of 1.5 Powers and roots: add the powers <!-- engmath-1.5-tiktok-8 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short2-add-the-powers.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/tiktok.md (Short 2)`
- [ ] **20:00 · Instagram + Facebook Reels** · Short 2 of 1.5 Powers and roots: add the powers <!-- engmath-1.5-reels-9 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short2-add-the-powers.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/instagram.md and facebook.md (Short 2)`

### Sunday 31 January 2027

- [ ] **18:00 · YouTube Shorts + X** · Short 3 of 1.5 Powers and roots: square of a sum <!-- engmath-1.5-short-10 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short3-square-of-a-sum.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/youtube.md (Short 3) and x.md (Post 3)`
- [ ] **19:00 · TikTok** · Short 3 of 1.5 Powers and roots: square of a sum <!-- engmath-1.5-tiktok-11 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short3-square-of-a-sum.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/tiktok.md (Short 3)`
- [ ] **20:00 · Instagram + Facebook Reels** · Short 3 of 1.5 Powers and roots: square of a sum <!-- engmath-1.5-reels-12 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short3-square-of-a-sum.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/instagram.md and facebook.md (Short 3)`

### Monday 01 February 2027

- [ ] **18:00 · YouTube Shorts + X** · Short 4 of 1.5 Powers and roots: power zero <!-- engmath-1.5-short-13 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short4-power-zero.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/youtube.md (Short 4) and x.md (Post 4)`
- [ ] **19:00 · TikTok** · Short 4 of 1.5 Powers and roots: power zero <!-- engmath-1.5-tiktok-14 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short4-power-zero.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/tiktok.md (Short 4)`
- [ ] **20:00 · Instagram + Facebook Reels** · Short 4 of 1.5 Powers and roots: power zero <!-- engmath-1.5-reels-15 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short4-power-zero.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/instagram.md and facebook.md (Short 4)`

### Tuesday 02 February 2027

- [ ] **18:00 · YouTube Shorts + X** · Short 5 of 1.5 Powers and roots: minus three squared <!-- engmath-1.5-short-16 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short5-minus-three-squared.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/youtube.md (Short 5) and x.md (Post 5)`
- [ ] **19:00 · TikTok** · Short 5 of 1.5 Powers and roots: minus three squared <!-- engmath-1.5-tiktok-17 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short5-minus-three-squared.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/tiktok.md (Short 5)`
- [ ] **20:00 · Instagram + Facebook Reels** · Short 5 of 1.5 Powers and roots: minus three squared <!-- engmath-1.5-reels-18 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short5-minus-three-squared.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/instagram.md and facebook.md (Short 5)`

### Wednesday 03 February 2027

- [ ] **18:00 · YouTube Shorts + X** · Short 6 of 1.5 Powers and roots: power one half <!-- engmath-1.5-short-19 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short6-power-one-half.mp4`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/youtube.md (Short 6) and x.md (Post 6)`
- [ ] **19:00 · TikTok** · Short 6 of 1.5 Powers and roots: power one half <!-- engmath-1.5-tiktok-20 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short6-power-one-half.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/tiktok_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/tiktok.md (Short 6)`
- [ ] **20:00 · Instagram + Facebook Reels** · Short 6 of 1.5 Powers and roots: power one half <!-- engmath-1.5-reels-21 -->
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/shorts/Arithmetic-1.5-short6-power-one-half.mp4`
  - file: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/thumbnails/vertical_1080x1920.png`
  - text: `engineering-mathematics/01-Arithmetic/output/1.5-Powers-and-roots/posts/instagram.md and facebook.md (Short 6)`
