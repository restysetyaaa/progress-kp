import os
import sys
import json
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ['https://www.googleapis.com/auth/drive']

def get_drive_service(creds_json_str):
    info = json.loads(creds_json_str)
    creds = service_account.Credentials.from_service_account_info(info, scopes=SCOPES)
    return build('drive', 'v3', credentials=creds)

def get_or_create_subfolder(service, parent_id, folder_name):
    query = f"'{parent_id}' in parents and name = '{folder_name}' and mimeType = 'application/vnd.google-apps.folder' and trashed = false"
    res = service.files().list(q=query, spaces='drive', fields='files(id, name)').execute()
    files = res.get('files', [])
    if files:
        return files[0]['id']
    
    file_metadata = {
        'name': folder_name,
        'mimeType': 'application/vnd.google-apps.folder',
        'parents': [parent_id]
    }
    folder = service.files().create(body=file_metadata, fields='id').execute()
    return folder.get('id')

def upload_or_update_file(service, parent_id, local_file_path, target_name, overwrite=True):
    media = MediaFileUpload(local_file_path, mimetype='application/pdf', resumable=True)
    
    # Cari apakah file sudah ada di folder target
    query = f"'{parent_id}' in parents and name = '{target_name}' and trashed = false"
    res = service.files().list(
        q=query,
        spaces='drive',
        fields='files(id, name)',
        supportsAllDrives=True,
        includeItemsFromAllDrives=True
    ).execute()
    files = res.get('files', [])
    
    if files:
        file_id = files[0]['id']
        print(f"Updating existing file '{target_name}' (ID: {file_id})...")
        updated_file = service.files().update(
            fileId=file_id,
            media_body=media,
            fields='id, name, webViewLink',
            supportsAllDrives=True
        ).execute()
        print(f"Updated successfully: {updated_file.get('webViewLink')}")
        return updated_file

    print(f"Uploading new file '{target_name}'...")
    file_metadata = {
        'name': target_name,
        'parents': [parent_id]
    }
    new_file = service.files().create(
        body=file_metadata,
        media_body=media,
        fields='id, name, webViewLink',
        supportsAllDrives=True
    ).execute()
    print(f"Uploaded successfully: {new_file.get('webViewLink')}")
    return new_file

def main():
    creds_json = os.environ.get('GDRIVE_CREDENTIALS')
    parent_folder_id = os.environ.get('GDRIVE_FOLDER_ID')
    target_file_id = os.environ.get('GDRIVE_FILE_ID')
    pdf_path = sys.argv[1] if len(sys.argv) > 1 else 'buku-kp-pens-latex/build/main_buku.pdf'
    tag_name = os.environ.get('GITHUB_REF_NAME', '')
    is_tag = os.environ.get('GITHUB_REF_TYPE') == 'tag'
    
    if not creds_json:
        print("Error: GDRIVE_CREDENTIALS is missing!")
        sys.exit(1)
        
    if not os.path.exists(pdf_path):
        print(f"Error: PDF file not found at {pdf_path}")
        sys.exit(1)

    service = get_drive_service(creds_json)
    media = MediaFileUpload(pdf_path, mimetype='application/pdf', resumable=True)
    
    # 1. Update file Buku_KP_LATEST.pdf
    print("=== 1. SYNC LATEST VERSION (OVERWRITE) ===")
    if target_file_id:
        print(f"Updating file directly via GDRIVE_FILE_ID: {target_file_id}...")
        updated = service.files().update(
            fileId=target_file_id,
            media_body=media,
            fields='id, name, webViewLink',
            supportsAllDrives=True
        ).execute()
        print(f"Successfully updated! Link: {updated.get('webViewLink')}")
    elif parent_folder_id:
        upload_or_update_file(service, parent_folder_id, pdf_path, 'Buku_KP_LATEST.pdf', overwrite=True)
    else:
        print("Error: Neither GDRIVE_FILE_ID nor GDRIVE_FOLDER_ID is set!")
        sys.exit(1)
    
    # 2. Jika triggered oleh Git Tag (misal: v1-bimbingan-bab1), buat snapshot di Arsip-Revisi
    if is_tag and tag_name and parent_folder_id:
        print(f"=== 2. SNAPSHOT VERSION DETECTED (TAG: {tag_name}) ===")
        archive_folder_id = get_or_create_subfolder(service, parent_folder_id, 'Arsip-Revisi')
        archive_filename = f"Buku_KP_{tag_name}.pdf"
        upload_or_update_file(service, archive_folder_id, pdf_path, archive_filename, overwrite=False)
        print(f"Snapshot archived permanently as '{archive_filename}'.")
    else:
        print("Non-tag push detected. Snapshot to Arsip-Revisi skipped.")

if __name__ == '__main__':
    main()
