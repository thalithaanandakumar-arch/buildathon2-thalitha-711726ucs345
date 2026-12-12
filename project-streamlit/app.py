import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Findil - Lost & Found",
    page_icon="🔎",
    layout="wide"
)

# Initialize storage
if "posts" not in st.session_state:
    st.session_state["posts"] = []

# Sidebar
with st.sidebar:
    st.title("🔎 Findil")
    st.write("Your Smart Lost & Found Platform")
    st.caption("Developed by Thalitha")

# Main title
st.title("🔎 Findil - Lost & Found")
st.caption("Lost Something? Find It Here!")

st.divider()

# Post item form
st.header("📝 Post a Lost or Found Item")

with st.form("item_form", clear_on_submit=True):

    col1, col2 = st.columns(2)

    with col1:
        item_name = st.text_input("Item Name")

        item_type = st.radio(
            "Item Type",
            ["Lost", "Found"],
            horizontal=True
        )

        location = st.text_input("Place / Location")

        item_date = st.date_input("Date")

    with col2:
        contact = st.text_input("Contact Details")

        description = st.text_area("Item Description")

        photo = st.file_uploader(
            "Upload Item Photo (Optional)",
            type=["png", "jpg", "jpeg"]
        )

    submit = st.form_submit_button("➕ Post Item")

    if submit:
        if item_name.strip() and location.strip() and contact.strip():

            new_item = {
                "name": item_name,
                "type": item_type,
                "location": location,
                "date": str(item_date),
                "contact": contact,
                "description": description,
                "photo": photo.getvalue() if photo else None,
                "returned": False
            }

            st.session_state["posts"].append(new_item)

            st.success("Item posted successfully!")

        else:
            st.warning(
                "Please enter Item Name, Location and Contact Details."
            )

st.divider()

# Display all items
st.header("📦 All Lost & Found Items")

search = st.text_input("🔍 Search by Item Name")

filter_type = st.selectbox(
    "Filter Items",
    ["All", "Lost", "Found", "Returned"]
)

posts = st.session_state["posts"]

for i, item in enumerate(posts):

    if search and search.lower() not in item["name"].lower():
        continue

    if filter_type == "Lost" and item["type"] != "Lost":
        continue

    if filter_type == "Found" and item["type"] != "Found":
        continue

    if filter_type == "Returned" and not item["returned"]:
        continue

    if filter_type != "Returned" and filter_type != "All" and item["returned"]:
        continue

    with st.container(border=True):

        st.subheader(item["name"])

        st.write("Type:", item["type"])
        st.write("Location:", item["location"])
        st.write("Date:", item["date"])
        st.write("Description:", item["description"])

        if item["photo"]:
            st.image(item["photo"], width=200)

        st.write("Status:",
                 "Returned" if item["returned"] else "Not Returned")

        if not item["returned"]:
            if st.button("✅ Mark as Returned", key=f"return_{i}"):
                st.session_state["posts"][i]["returned"] = True
                st.rerun()

        st.caption("Contact details are available to the project administrator.")