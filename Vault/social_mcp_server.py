from mcp.server.fastmcp import FastMCP
from facebook_poster import FacebookPoster
from instagram_poster import InstagramPoster
from twitter_poster import TwitterPoster
from social_summary_generator import generate_social_summary

mcp = FastMCP("SocialMCP")

fb = FacebookPoster()
ig = InstagramPoster()
tw = TwitterPoster()

@mcp.tool()
def social_post_facebook(message: str, image_url: str = None):
    """Post to Facebook"""
    return fb.create_facebook_post(message, image_url)

@mcp.tool()
def social_post_instagram(image_url: str, caption: str):
    """Post to Instagram"""
    return ig.create_instagram_post(image_url, caption)

@mcp.tool()
def social_post_twitter(text: str):
    """Post to Twitter/X"""
    return tw.post_tweet(text)

@mcp.tool()
def social_get_summary():
    """Get combined social media summary"""
    return generate_social_summary()

if __name__ == "__main__":
    mcp.run()
