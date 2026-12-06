@echo off
REM Runs the full Python pipeline. Double-click or run from cmd inside the project folder.
python scripts\00_make_test_data.py || goto :err
python scripts\01_clean_transform.py --test || goto :err
python scripts\01_clean_transform.py || goto :err
python scripts\02_reconcile_and_insights.py || goto :err
python scripts\03_build_dashboard.py || goto :err
echo.
echo ALL STEPS DONE. Open dashboard\sales_dashboard.html
goto :eof
:err
echo A step failed - see the error above.
