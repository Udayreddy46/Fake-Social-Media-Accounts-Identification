import streamlit as st
import instaloader

# Function to classify account as real or fake
def classify_account(profile):
    if profile.profile_pic_url == "No profile picture":
        return "❌ Fake (No Profile Picture)"
    if profile.mediacount < 5:
        return "❌ Fake (Less than 5 posts)"
    if profile.followees > profile.followers * 5:
        return "❌ Fake (Unbalanced following ratio)"
    if not profile.biography or profile.biography.strip() == "":
        return "❌ Fake (No bio)"
    return "✅ Real Account"

# Function to check Instagram profile details
def check_instagram_account(username):
    L = instaloader.Instaloader()
    try:
        profile = instaloader.Profile.from_username(L.context, username)
        account_data = {
            "Username": profile.username,
            "Followers": profile.followers,
            "Following": profile.followees,
            "Posts": profile.mediacount,
            "Bio": profile.biography if profile.biography else "No bio",
            "Profile Picture": profile.profile_pic_url if profile.profile_pic_url else "No profile picture",
        }
        account_data["Status"] = classify_account(profile)
        return account_data
    except:
        return None

# Streamlit UI
st.title("Instagram Fake Account Checker")
username = st.text_input("Enter Instagram Username:")

if st.button("Check Account"):
    data = check_instagram_account(username)
    if data:
        st.subheader("Account Details")
        for key, value in data.items():
            st.write(f"**{key}:** {value}")
        st.subheader("Verdict:")
        st.success(data["Status"]) if "Real" in data["Status"] else st.error(data["Status"])
    else:
        st.error("Account not found or private.")