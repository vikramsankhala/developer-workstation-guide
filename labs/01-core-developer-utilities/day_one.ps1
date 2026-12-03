# Not run: no Windows machine was available when this was written.
mkdir studio-day1; Set-Location studio-day1
git init -b main
"id,name,batch,present`n1,Asha,A,1`n2,Ravi,B,0`n3,Meena,A,1" | Set-Content attendance.csv
rg -n "Ravi" .
duckdb -c "SELECT batch, SUM(present) AS present, COUNT(*) AS enrolled FROM 'attendance.csv' GROUP BY batch ORDER BY batch"
git add attendance.csv
git commit -m "Add day-one attendance sample"
git log --oneline
