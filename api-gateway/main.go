package main

import (
	"encoding/json"
	"log"
	"net/http"
)

func health(w http.ResponseWriter, _ *http.Request) {
	w.Header().Set("Content-Type", "application/json")
	_ = json.NewEncoder(w).Encode(map[string]string{"status": "ok", "service": "go-gateway"})
}

func main() {
	http.HandleFunc("/health", health)
	log.Println("api gateway listening on :8095")
	log.Fatal(http.ListenAndServe(":8095", nil))
}

