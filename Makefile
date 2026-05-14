.PHONY: audit api dashboard

audit:
	npm run audit

api:
	uvicorn services.causal_api.app.main:app --reload --port 8021

dashboard:
	npm --prefix frontend-dashboard run dev

