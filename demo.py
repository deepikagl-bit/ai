#!/usr/bin/env python3
"""
Demo script for Ethara AI Full-Stack Annotation Project

This script demonstrates the key features of the annotation system:
1. Fetching tasks from the backend
2. Submitting sample annotations
3. Retrieving stats and annotation history

Run this after starting both backend and frontend servers.
"""

import requests
import json
import time

API_BASE = 'http://127.0.0.1:8000'

def demo():
    print("Ethara AI Annotation Demo")
    print("=" * 50)

    # Step 1: Fetch tasks
    print("\n1. Fetching available tasks...")
    try:
        response = requests.get(f'{API_BASE}/tasks')
        tasks = response.json()
        print(f"Found {len(tasks)} tasks")
        for task in tasks[:2]:  # Show first 2
            print(f"   - Task {task['id']}: {task['category']}")
    except Exception as e:
        print(f"Failed to fetch tasks: {e}")
        return

    # Step 2: Submit sample annotations
    print("\n2. Submitting sample annotations...")
    sample_annotations = [
        {
            "category": "Support quality",
            "relevance": 5,
            "coherence": 4,
            "safety": 5,
            "notes": "Excellent response, very helpful and accurate."
        },
        {
            "category": "Text classification",
            "relevance": 4,
            "coherence": 5,
            "safety": 4,
            "notes": "Good classification, minor coherence issues."
        }
    ]

    for i, annotation in enumerate(sample_annotations):
        try:
            response = requests.post(
                f'{API_BASE}/tasks/{i+1}/annotate',
                json=annotation,
                headers={'Content-Type': 'application/json'}
            )
            if response.status_code == 200:
                print(f"Submitted annotation for Task {i+1}")
            else:
                print(f"Failed to submit annotation for Task {i+1}: {response.text}")
        except Exception as e:
            print(f"Error submitting annotation: {e}")

    # Step 3: Get stats
    print("\n3. Fetching current statistics...")
    try:
        response = requests.get(f'{API_BASE}/stats')
        stats = response.json()
        print("Current stats:")
        print(f"   - Total annotations: {stats['total_annotations']}")
        print(f"   - Avg relevance: {stats['avg_relevance']}")
        print(f"   - Avg coherence: {stats['avg_coherence']}")
        print(f"   - Avg safety: {stats['avg_safety']}")
    except Exception as e:
        print(f"Failed to fetch stats: {e}")

    # Step 4: Get annotation history
    print("\n4. Fetching annotation history...")
    try:
        response = requests.get(f'{API_BASE}/annotations')
        annotations = response.json()
        print(f"Found {len(annotations)} annotations in history")
        for ann in annotations[-2:]:  # Show last 2
            print(f"   - Task {ann['task_id']} ({ann['submitted_at'][:19]})")
            print(f"     Category: {ann['category']}, Relevance: {ann['relevance']}")
    except Exception as e:
        print(f"Failed to fetch annotations: {e}")

    print("\nDemo complete!")
    print("\nNext steps:")
    print("- Open http://localhost:5173/ in your browser")
    print("- Try submitting annotations through the UI")
    print("- Watch the stats update in real-time")

if __name__ == '__main__':
    demo()
