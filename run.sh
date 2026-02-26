#!/bin/bash

echo "Starting Telemedicine Suite..."
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt
echo ""
echo "Starting Streamlit application..."
streamlit run app.py
