import duckdb
from pathlib import Path

def run():
    with duckdb.connect() as db:
        source = Path(__file__).parent / "Tech Layoffs_Cleaned.csv"
        db.execute("CREATE TABLE raw AS SELECT * FROM read_csv(?, all_varchar=true, nullstr=['', 'NULL', 'null'])", [str(source)])
        db.execute('''CREATE TABLE cleaned AS SELECT company, industry, try_cast(total_laid_off AS BIGINT) total_laid_off, coalesce(try_cast("date" AS DATE),cast(try_strptime("date",'%m/%d/%Y') AS DATE)) event_date FROM raw''')
        db.execute((Path(__file__).parent / "analysis.sql").read_text())
        assert db.execute("SELECT count(*) FROM monthly").fetchone()[0]>0
        assert db.execute("SELECT sum(reported_layoffs) FROM monthly").fetchone()[0]==db.execute("SELECT sum(total_laid_off) FROM cleaned WHERE event_date IS NOT NULL").fetchone()[0]
        print(db.execute("SELECT * FROM monthly ORDER BY month_start").fetchdf().to_string(index=False))
if __name__=="__main__":
    run()
