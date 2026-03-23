import uvicorn
from fastapi import FastAPI

from countries.routers import router
from worldeconomy_state.regionstability.routers import reg_stab_router
from worldeconomy_state.worldcosts.routers import costs_router

app = FastAPI()
app.include_router(router)
app.include_router(costs_router)
app.include_router(reg_stab_router)

if __name__ == "__main__":
    uvicorn.run(app)

