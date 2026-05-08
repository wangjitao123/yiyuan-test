CREATE CONSTRAINT syndrome_name IF NOT EXISTS FOR (n:Syndrome) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT formula_name IF NOT EXISTS FOR (n:Formula) REQUIRE n.name IS UNIQUE;
CREATE CONSTRAINT therapy_name IF NOT EXISTS FOR (n:Therapy) REQUIRE n.name IS UNIQUE;

MERGE (s1:Syndrome {name: '脾肾气虚'})
MERGE (s2:Syndrome {name: '气血两虚'})
MERGE (t1:Therapy {name: '健脾益肾'})
MERGE (t2:Therapy {name: '双补气血'})
MERGE (f1:Formula {name: '归脾汤合左归丸'})
MERGE (f2:Formula {name: '八珍汤'})
MERGE (s1)-[:TREATED_BY]->(t1)
MERGE (s2)-[:TREATED_BY]->(t2)
MERGE (t1)-[:REPRESENTED_BY]->(f1)
MERGE (t2)-[:REPRESENTED_BY]->(f2);
