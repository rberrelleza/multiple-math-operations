#!/bin/sh
watchmedo auto-restart --directory=operations_app --pattern=*.py --recursive -- celery -A myapp worker "$@" --loglevel=info