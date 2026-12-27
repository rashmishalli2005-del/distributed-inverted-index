# Distributed Inverted Index Engine for Search Engines

A Big Data Analytics mini-project implementing positional inverted indexes with MapReduce-style parallel processing and TF-IDF search.

## Run instantly (Windows, macOS, Linux)
1. Extract the ZIP.
2. Open `index.html` in Chrome or Edge. On Windows, double-click `START_PROJECT.bat` if preferred.
3. Six sample documents are indexed automatically. Search Hadoop or search engine.
4. Add your own TXT files, choose 1/2/4/8 workers, build, compare performance, explore postings and export JSON.

No Python, Flask, npm, server, network or paid API is needed for the browser application. Uploaded files stay in the current browser session; refreshing resets the sample collection.

## Architecture
Document collection → preprocessing → map & local combine in Web Workers → deterministic hash partition (shuffle) → parallel reducer workers → inverted index → TF-IDF ranking.

Mapper emits term → document → positions; local combining groups repeated terms, shuffle sends each term to exactly one reducer partition, reducers merge postings. Search reads postings directly, supports OR/AND and ranks by (1 + ln(tf)) × (1 + ln((N+1)/(df+1))). Index timings are measured live and include worker startup. Postings metric counts term-document entries. Token positions start at zero after stop-word filtering. A clearly labeled sequential fallback is used if workers are unavailable.

**Scope:** The browser demo executes parallel workers on one device; it is not a multi-machine Hadoop cluster. The Hadoop source below is the optional cluster implementation, not used by the webpage.

## Optional Hadoop Streaming
Requires a configured Hadoop/HDFS environment with Python 3 on all task nodes. From this project folder, adjust the streaming jar path, and use a new output directory for each run.

```bash
python3 hadoop/prepare_input.py sample_documents > input.tsv
hdfs dfs -mkdir -p /user/$USER/indexlab-input
hdfs dfs -put -f input.tsv /user/$USER/indexlab-input/
hadoop jar /path/to/hadoop-streaming.jar \
  -D mapreduce.job.reduces=2 \
  -files hadoop/mapper.py,hadoop/reducer.py \
  -mapper "python3 mapper.py" \
  -combiner "python3 reducer.py" \
  -reducer "python3 reducer.py" \
  -input /user/$USER/indexlab-input \
  -output /user/$USER/indexlab-output
hdfs dfs -cat /user/$USER/indexlab-output/part-*
```

Local pipeline check (Linux/macOS/Git Bash):
```bash
python3 hadoop/prepare_input.py sample_documents | python3 hadoop/mapper.py | sort | python3 hadoop/reducer.py
```

## Publish for your professor (free GitHub Pages)
1. Sign in to https://github.com and create a repository named `distributed-inverted-index`, choose Public.
2. Upload **all extracted contents** (not the ZIP or outer folder): index.html, style.css, app.js, START_PROJECT.bat, README.md, sample_documents and hadoop. Commit to main.
3. Repository Settings → Pages → Build and deployment → Deploy from a branch → main → / (root) → Save.
4. Wait until Pages shows the deployed address. Open it in an incognito window.
5. Paste the actual repository URL into the activity form. Also provide the live Pages URL if there is a slot or notes field.
   - Code example: https://github.com/YOUR-USERNAME/distributed-inverted-index
   - Live demo example: https://YOUR-USERNAME.github.io/distributed-inverted-index/
   Replace YOUR-USERNAME with your account name; these are placeholders, not published links.

## Files
- index.html: user interface
- style.css: responsive styling
- app.js: real parallel map/shuffle/reduce, search and metrics
- START_PROJECT.bat: Windows browser launcher (not a compiled EXE)
- sample_documents/: six sample TXT documents
- hadoop/: input preparation, mapper, reducer/combiner
