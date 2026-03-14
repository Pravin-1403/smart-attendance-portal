from supabase_client import supabase

response = supabase.table("students").select("*").execute()

print(response)