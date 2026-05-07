from django.http import HttpResponse

def post_details(request, post_id):
    return HttpResponse(f"<h1>Post Details</h1><p>Post ID: {post_id}</p>")

def user_profile(request, username):
    return HttpResponse(f"<h1>User Profile</h1><p>Username: {username}</p>")