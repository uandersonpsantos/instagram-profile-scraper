from curl_cffi import requests

def get_profile(username):
    url = f"https://www.instagram.com/api/v1/users/web_profile_info/?username={username}"

    headers = {
        "x-ig-app-id": "936619743392459",
        "x-requested-with": "XMLHttpRequest",
        "x-asbd-id": "359341",
        "sec-ch-ua": '"Google Chrome";v="142", "Not.A/Brand";v="8", "Chromium";v="142"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-site": "same-origin",
        "sec-fetch-mode": "cors",
        "sec-fetch-dest": "empty",
        "referer": f"https://www.instagram.com/{username}/",
        "accept": "*/*",
        "accept-language": "en-US,en;q=0.9",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
    }

    response = requests.get(url, headers=headers, impersonate="chrome142")

    if response.status_code != 200:
        print(f"Error: HTTP {response.status_code}")
        return

    data = response.json()
    user = data["data"]["user"]

    print(f"Username:              {user['username']}")
    print(f"Full Name:             {user['full_name']}")
    print(f"ID:                    {user['id']}")
    print(f"FBID:                  {user['fbid']}")
    print(f"EIMU ID:               {user['eimu_id']}")
    print(f"Biography:             {user['biography']}")
    print(f"Bio Links:             {user['bio_links']}")
    print(f"External URL:          {user['external_url']}")
    print(f"Pronouns:              {user['pronouns']}")
    print(f"Followers:             {user['edge_followed_by']['count']}")
    print(f"Following:             {user['edge_follow']['count']}")
    print(f"Posts:                 {user['edge_owner_to_timeline_media']['count']}")
    print(f"Reels:                 {user['edge_felix_video_timeline']['count']}")
    print(f"Highlights:            {user['highlight_reel_count']}")
    print(f"Saved Media:           {user['edge_saved_media']['count']}")
    print(f"Collections:           {user['edge_media_collections']['count']}")
    print(f"Mutual Followers:      {user['edge_mutual_followed_by']['count']}")
    print(f"Pinned Channels:       {user['pinned_channels_list_count']}")
    print(f"Private:               {user['is_private']}")
    print(f"Verified:              {user['is_verified']}")
    print(f"Verified by MV4B:      {user['is_verified_by_mv4b']}")
    print(f"Business Account:      {user['is_business_account']}")
    print(f"Professional Account:  {user['is_professional_account']}")
    print(f"Regulated C18:         {user['is_regulated_c18']}")
    print(f"Joined Recently:       {user['is_joined_recently']}")
    print(f"Embeds Disabled:       {user['is_embeds_disabled']}")
    print(f"Supervision Enabled:   {user['is_supervision_enabled']}")
    print(f"Has AR Effects:        {user['has_ar_effects']}")
    print(f"Has Clips:             {user['has_clips']}")
    print(f"Has Guides:            {user['has_guides']}")
    print(f"Has Channel:           {user['has_channel']}")
    print(f"Hide Like Counts:      {user['hide_like_and_view_counts']}")
    print(f"Show Text Post Badge:  {user['show_text_post_app_badge']}")
    print(f"Country Block:         {user['country_block']}")
    print(f"Blocked by Viewer:     {user['blocked_by_viewer']}")
    print(f"Followed by Viewer:    {user['followed_by_viewer']}")
    print(f"Follows Viewer:        {user['follows_viewer']}")
    print(f"Requested by Viewer:   {user['requested_by_viewer']}")
    print(f"Has Requested Viewer:  {user['has_requested_viewer']}")
    print(f"Business Email:        {user['business_email']}")
    print(f"Business Phone:        {user['business_phone_number']}")
    print(f"Business Category:     {user['business_category_name']}")
    print(f"Category:              {user['category_name']}")
    print(f"Guardian ID:           {user['guardian_id']}")
    print(f"AI Agent Type:         {user['ai_agent_type']}")
    print(f"AI Agent Owner:        {user['ai_agent_owner_username']}")
    print(f"Profile Pic:           {user['profile_pic_url']}")
    print(f"Profile Pic HD:        {user['profile_pic_url_hd']}")


username = input("Username: ").strip()
get_profile(username)
