from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from datetime import datetime
import sqlite3

app = FastAPI()
conn = sqlite3.connect("social_media.db", check_same_thread=False)
cursor = conn.cursor()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

facebook_posts = [
    "Welcome to Facebook",
    "FastAPI Project Post",
    "Social Media Dashboard Post"
]

instagram_posts = [
    "My First Reel",
    "FastAPI with Instagram",
    "Dashboard Demo Post"
]

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login.html"
    )


@app.get("/facebook")
async def facebook_login(request: Request):

    cursor.execute("SELECT post_text FROM facebook_posts")
    posts = [row[0] for row in cursor.fetchall()]

    return templates.TemplateResponse(
        request=request,
        name="facebook.html",
        context={
            "posts": posts,
            "total_posts": len(posts)
        }
    )


@app.get("/instagram")
async def instagram_login(request: Request):

    cursor.execute("SELECT post_text FROM instagram_posts")
    posts = [row[0] for row in cursor.fetchall()]

    return templates.TemplateResponse(
        request=request,
        name="instagram.html",
        context={
            "posts": posts,
            "total_posts": len(posts)
        }
    )

@app.post("/create-post")
async def create_post(post_text: str = Form(...)):

    created_at = datetime.now().strftime("%y-%m-%d %H:%M:%S")

    cursor.execute(
        "INSERT INTO facebook_posts (post_text, created_at) Values(?,?)",
        (post_text, created_at)
    )
    conn.commit()
    print("POSTS=", facebook_posts)

    return RedirectResponse(
        url="/facebook",
        status_code=303
    )

@app.post("/create-instagram-post")
async def create_instagram_post(post_text: str = Form(...)):

    created_at = datetime.now().strftime("%y-%m-%d %H:%M:%S")

    cursor.execute(
        "INSERT INTO instagram_posts (post_text,created_at) Values(?,?)",
        (post_text, created_at)
    )
    conn.commit()
    print("POSTS =", instagram_posts)

    return RedirectResponse(
        url="/instagram",
        status_code=303
    )

@app.get("/login")
async def login_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="login_page.html"
    )

@app.post("/login")
async def login(username: str = Form(...), password: str = Form(...)):

    if username == "admin" and password == "admin123":
        return RedirectResponse(
            url="/",
            status_code=303
        )

    return {
        "message": "Invalid Username or Password"
    }