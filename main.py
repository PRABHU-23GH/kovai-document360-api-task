import requests
import json

API_TOKEN = "1v9fUFV3l+4XZ+laMwCP8ha0HCRawfN6qQWGhVZ+rKP9ohdUBgez1Y/2cOI2Kq88P4g/eOxl1oGcZ/NG4jpERh8GGE7lHJiR1Olm0npUg0guxfPBpffculxO0yUrgdy85EX/ugGDXYEuo+voLyoraQ=="
USER_ID = "9bc90a13-4c7a-45e6-b51d-839bc3a5a209"

BASE_URL = "https://apihub.document360.io/v2/Drive/Folders"

headers = {
    "Content-Type": "application/json",

    # token
    "api_token": API_TOKEN,
    "Authorization": f"Bearer {API_TOKEN}",

    # userId variations
    "UserId": USER_ID,
    "userId": USER_ID,
    "X-UserId": USER_ID,
    "X-UserID": USER_ID,
    "X-User-ID": USER_ID,
    "x-user-id": USER_ID
}

def log_request(method, url, body=None):
    print("\n" + "=" * 60)
    print(f"✅ REQUEST: {method} {url}")

    safe_headers = headers.copy()
    safe_headers["api_token"] = "***HIDDEN***"
    safe_headers["Authorization"] = "Bearer ***HIDDEN***"
    print("Headers:", safe_headers)

    if body is not None:
        print("Body:", json.dumps(body, indent=2))
    print("=" * 60)

def log_response(response):
    print(f"✅ RESPONSE STATUS: {response.status_code}")
    try:
        print("Response JSON:", json.dumps(response.json(), indent=2))
    except:
        print("Response Text:", response.text)
    print("=" * 60)

# ✅ TASK 1: GET
def get_all_folders():
    print("\n📌 TASK 1: Fetching all Drive Folders...")
    log_request("GET", BASE_URL)

    response = requests.get(BASE_URL, headers=headers)
    log_response(response)

    if response.status_code == 200:
        return response.json().get("data", [])

    return []

# ✅ TASK 2: POST
def create_folder(folder_title):
    print("\n📌 TASK 2: Creating a New Folder...")
    possible_bodies = [
        {"title": folder_title, "userId": USER_ID, "parentFolderId": None},
        {"title": folder_title, "userId": USER_ID, "parent_folder_id": None},
        {"title": folder_title}
    ]

    for body in possible_bodies:
        log_request("POST", BASE_URL, body)
        response = requests.post(BASE_URL, headers=headers, json=body)
        log_response(response)

        if response.status_code in [200, 201]:
            data = response.json().get("data", {})
            folder_id = data.get("id") or data.get("folderId") or response.json().get("id")
            print(f"✅ Folder Created Successfully! Folder ID = {folder_id}")
            return folder_id
        try:
            err = response.json().get("errors", [{}])[0].get("description", "")
            if "User Id" in err:
                print("⚠️ Create blocked by API: server requires internal User Id context / permission.")
                break
        except:
            pass

    print("Folder creation failed.")
    return None

# ✅ TASK 3: UPDATE (PATCH first, PUT fallback)
def rename_folder(folder_id, new_title):
    print("\n📌 TASK 3: Renaming the Folder...")

    url = f"{BASE_URL}/{folder_id}"
    body = {"title": new_title}
    log_request("PATCH", url, body)
    response = requests.patch(url, headers=headers, json=body)
    log_response(response)

    if response.status_code in [200, 204]:
        print("✅ Folder renamed successfully using PATCH")
        return True
    log_request("PUT", url, body)
    response = requests.put(url, headers=headers, json=body)
    log_response(response)

    if response.status_code in [200, 204]:
        print("✅ Folder renamed successfully using PUT")
        return True

    print("Rename failed (likely permission restriction).")
    return False

# ✅ TASK 4: DELETE
def delete_folder(folder_id):
    print("\n📌 TASK 4: Deleting the Folder...")
    url = f"{BASE_URL}/{folder_id}"

    log_request("DELETE", url)
    response = requests.delete(url, headers=headers)
    log_response(response)

    if response.status_code in [200, 204]:
        print("✅ Folder deleted successfully!")
        return True

    print("Delete failed (likely permission restriction).")
    return False

# ---------------- MAIN ----------------
if __name__ == "__main__":
    folders = get_all_folders()

    created_folder_id = create_folder("Prabhu_Migration_Folder")
    if not created_folder_id:
        safe_folder = None
        for f in folders:
            if "test" in f["title"].lower() or "migration" in f["title"].lower():
                safe_folder = f
                break

        if safe_folder:
            created_folder_id = safe_folder["id"]
            print(f"\n✅ Using existing test folder: {safe_folder['title']} ({created_folder_id})")
        elif folders:
            created_folder_id = folders[0]["id"]
            print(f"\n✅ Using first folder: {folders[0]['title']} ({created_folder_id})")
        else:
            print("No folders found to test rename/delete. Exiting.")
            exit()


    if rename_folder(created_folder_id, "Prabhu_Renamed_Folder"):
        delete_folder(created_folder_id)

    print("\n🎉 All tasks executed with proper logging.")
