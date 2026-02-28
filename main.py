from typing import Any

import httpx
from fastapi import FastAPI, HTTPException

app = FastAPI(title="GitHub CV API")

GITHUB_API_URL = "https://api.github.com/users/{username}"


@app.get("/")
def health() -> dict[str, str]:
    return {"status": "ok", "message": "API no ar"}


@app.get("/cv/{username}")
async def get_cv_data(username: str) -> dict[str, Any]:
    user_url = GITHUB_API_URL.format(username=username)
    repos_url = f"{user_url}/repos"

    async with httpx.AsyncClient(timeout=20.0) as client:
        user_response = await client.get(user_url)

        if user_response.status_code == 404:
            raise HTTPException(status_code=404, detail="Usuário não encontrado no GitHub")
        if user_response.status_code != 200:
            raise HTTPException(status_code=502, detail="Erro ao consultar usuário no GitHub")

        repos_response = await client.get(repos_url)
        if repos_response.status_code != 200:
            raise HTTPException(status_code=502, detail="Erro ao consultar repositórios no GitHub")

    user_data = user_response.json()
    repos_data = repos_response.json()

    repos = [
        {
            "name": repo.get("name"),
            "html_url": repo.get("html_url"),
            "description": repo.get("description"),
            "language": repo.get("language"),
            "stargazers_count": repo.get("stargazers_count"),
            "forks_count": repo.get("forks_count"),
        }
        for repo in repos_data
    ]

    return {
        "login": user_data.get("login"),
        "avatar_url": user_data.get("avatar_url"),
        "html_url": user_data.get("html_url"),
        "name": user_data.get("name"),
        "bio": user_data.get("bio"),
        "location": user_data.get("location"),
        "blog": user_data.get("blog"),
        "repositorios": repos,
    }
