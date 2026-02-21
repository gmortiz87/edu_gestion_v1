import os
import io
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured

class GoogleDriveService:
    def __init__(self):
        self.scopes = ['https://www.googleapis.com/auth/drive']
        self.credentials_path = getattr(settings, 'GOOGLE_DRIVE_CREDENTIALS_PATH', None)
        print(f"DEBUG: Buscando credenciales en: {self.credentials_path}")
        
        if not self.credentials_path or not os.path.exists(self.credentials_path):
            raise ImproperlyConfigured(
                f"Google Drive credentials file not found at: {self.credentials_path}. "
                "Please ensure credentials.json exists and is configured in settings.py."
            )

        self.creds = service_account.Credentials.from_service_account_file(
            self.credentials_path, scopes=self.scopes
        )
        self.service = build('drive', 'v3', credentials=self.creds)

    def create_folder(self, name, parent_id=None):
        """
        Crea una carpeta en Google Drive y devuelve su ID.
        """
        file_metadata = {
            'name': name,
            'mimeType': 'application/vnd.google-apps.folder'
        }
        if parent_id:
            file_metadata['parents'] = [parent_id]
            
        try:
            print(f"DEBUG: Llamando a API de Drive para crear '{name}'...")
            file = self.service.files().create(body=file_metadata, fields='id').execute()
            folder_id = file.get('id')
            print(f"DEBUG: Carpeta creada exitosamente. ID: {folder_id}")
            return folder_id
        except Exception as e:
            # En producción, esto debería ir a un logger
            print(f"DEBUG ERROR en create_folder: {e}")
            return None

    def upload_file_to_drive(self, file_obj, folder_id):
        """
        Sube un archivo a una carpeta específica de Google Drive.
        file_obj: Un objeto de archivo (como los de Django InMemoryUploadedFile)
        """
        file_metadata = {
            'name': file_obj.name,
            'parents': [folder_id]
        }
        
        # Preparar el contenido para la subida
        media = MediaIoBaseUpload(file_obj, mimetype=file_obj.content_type, resumable=True)
        
        try:
            file = self.service.files().create(
                body=file_metadata,
                media_body=media,
                fields='id'
            ).execute()
            return file.get('id')
        except Exception as e:
            print(f"Error al subir archivo a Drive: {e}")
            return None
    def delete_file(self, file_id):
        """
        Elimina un archivo o carpeta en Google Drive por su ID.
        """
        try:
            print(f"DEBUG: Eliminando de Drive ID: {file_id}")
            self.service.files().delete(fileId=file_id).execute()
            return True
        except Exception as e:
            print(f"DEBUG ERROR en delete_file: {e}")
            return False