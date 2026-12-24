import os   
from dotenv import load_dotenv
from supabase import Client, ClientOptions, create_client

load_dotenv('backend/.env')

class SupabaseService:
    def __init__(self):
        self.supabase_url = os.getenv("SUPABASE_URL")
        self.supabase_key = os.getenv("SUPABASE_KEY")
        self.client: Client = create_client(self.supabase_url, self.supabase_key)

    def get_user(self, token: str):
        return self.client.auth.get_user(token).user

    def upload_file(
        self,
        path: str,
        file_bytes: bytes,
        content_type: str,
        access_token: str,
    ) -> str:
        user_client = create_client(
            self.supabase_url,
            self.supabase_key,
            ClientOptions(headers={"Authorization": f"Bearer {access_token}"}),
        )
        with user_client.storage as storage:
            bucket = storage.from_("media")
            bucket.upload(path, file_bytes, {"content-type": content_type})
            return bucket.get_public_url(path)