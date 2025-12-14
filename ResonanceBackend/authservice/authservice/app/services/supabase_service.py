from supabase import create_client, Client
from app.config import settings
from typing import Optional, Dict, Any


class SupabaseService:
    """Service for interacting with Supabase."""
    
    def __init__(self):
        self.client: Client = create_client(
            settings.supabase_url,
            settings.supabase_key
        )
        self.admin_client: Client = create_client(
            settings.supabase_url,
            settings.supabase_service_key
        )
    
    async def sign_up_with_supabase(self, email: str, password: str) -> Optional[Dict[str, Any]]:
        """
        Sign up a user using Supabase Auth.
        Returns user data or None if failed.
        """
        try:
            response = self.client.auth.sign_up({
                "email": email,
                "password": password
            })
            return response
        except Exception as e:
            print(f"Supabase signup error: {e}")
            return None
    
    async def sign_in_with_supabase(self, email: str, password: str) -> Optional[Dict[str, Any]]:
        """
        Sign in a user using Supabase Auth.
        Returns session data or None if failed.
        """
        try:
            response = self.client.auth.sign_in_with_password({
                "email": email,
                "password": password
            })
            return response
        except Exception as e:
            print(f"Supabase signin error: {e}")
            return None
    
    async def verify_token(self, token: str) -> Optional[Dict[str, Any]]:
        """Verify a Supabase token."""
        try:
            user = self.client.auth.get_user(token)
            return user
        except Exception as e:
            print(f"Token verification error: {e}")
            return None
    
    async def refresh_session(self, refresh_token: str) -> Optional[Dict[str, Any]]:
        """Refresh a Supabase session."""
        try:
            response = self.client.auth.refresh_session(refresh_token)
            return response
        except Exception as e:
            print(f"Session refresh error: {e}")
            return None
    
    async def sign_out(self, token: str) -> bool:
        """Sign out a user."""
        try:
            self.client.auth.sign_out()
            return True
        except Exception as e:
            print(f"Signout error: {e}")
            return False


# Global instance
supabase_service = SupabaseService()
