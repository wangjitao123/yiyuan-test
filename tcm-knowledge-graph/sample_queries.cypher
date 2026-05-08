MATCH (s:Syndrome)-[:TREATED_BY]->(t:Therapy)-[:REPRESENTED_BY]->(f:Formula)
RETURN s.name AS syndrome, t.name AS therapy, f.name AS formula;

MATCH (s:Syndrome {name: '脾肾气虚'})-[:TREATED_BY]->(:Therapy)-[:REPRESENTED_BY]->(f:Formula)
RETURN f.name AS recommended_formula;
