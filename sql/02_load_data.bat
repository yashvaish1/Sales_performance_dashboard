@echo off
REM 02_load_data.bat : loads all CSVs into Oracle with SQL*Loader.
REM Run from the PROJECT folder (not the sql folder):   sql\02_load_data.bat
REM Change the password below to your own before running. Do NOT push your real password to GitHub.
set CONN=project_user/YourPassword@localhost:1521/XEPDB1
for %%T in (dim_customer dim_product dim_location dim_date fact_sales) do (
  echo Loading %%T ...
  sqlldr userid=%CONN% control=sql\%%T.ctl log=sql\logs\%%T.log bad=sql\logs\%%T.bad
)
echo Done. Check sql\logs\*.log  -> "Rows successfully loaded"
