# Clara AI Automation Pipeline

## Overview

This project builds a zero-cost automation pipeline that converts
demo and onboarding call transcripts into structured account configuration
and Retell agent specifications.

## Architecture

Demo Call Transcript
↓
Extraction Script
↓
Account Memo JSON (v1)
↓
Agent Spec Generator

Onboarding Transcript
↓
Update Script
↓
Updated Memo JSON (v2)
↓
Agent Spec v2 + Changelog

## Folder Structure

dataset/
scripts/
outputs/
workflows/

## How to Run

python scripts/extract_demo.py
python scripts/generate_agent.py
python scripts/update_onboarding.py
python scripts/generate_agent_v2.py
