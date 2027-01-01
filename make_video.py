from moviepy import ImageClip
from moviepy.video.fx import FadeIn
clip = ImageClip("第一次开源贡献纪念卡 (1).jpg", duration=5)
clip = clip.resized(height=1280).with_effects([FadeIn(1)])
clip.write_videofile("my-first-video.mp4", fps=24)
print("视频做好了")