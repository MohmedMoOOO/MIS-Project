from neo4j import GraphDatabase

URI = "bolt://127.0.0.1:7687"
USERNAME = "neo4j"
PASSWORD = "12345678"   # حط الباسورد هنا


def main():
    driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))

    try:
        with driver.session() as session:
            print("Neo4j Task Started")
            print("Connected to Neo4j successfully.\n")

            session.run("""
                MATCH (n)
                WHERE n.demo = true
                DETACH DELETE n
            """)

            # 1) Create the graph, including nodes, relationships, and properties
            print("1) Create Graph")
            session.run("""
                CREATE (p:Person {name:'Demo Actor', born:1990, demo:true})
                CREATE (m:Movie {title:'Demo Movie', released:2025, demo:true})
                CREATE (p)-[:ACTED_IN {roles:['Hero'], demo:true}]->(m)
            """)
            print("Created:")
            print("- Person node: Demo Actor")
            print("- Movie node: Demo Movie")
            print("- Relationship: ACTED_IN with property roles=['Hero']\n")

            # 2) Attempt to delete some nodes, relationships, and properties
            print("2) Delete Operations")

            session.run("""
                MATCH (:Person {name:'Demo Actor', demo:true})-[r:ACTED_IN]->(:Movie {title:'Demo Movie', demo:true})
                DELETE r
            """)
            print("Deleted one relationship: Demo Actor -[ACTED_IN]-> Demo Movie")

            session.run("""
                MATCH (p:Person {name:'Keanu Reeves'})
                REMOVE p.born
            """)
            print("Deleted one property: removed 'born' from Keanu Reeves")

            session.run("""
                MATCH (m:Movie {title:'Demo Movie', demo:true})
                DETACH DELETE m
            """)
            print("Deleted one node: Demo Movie\n")

            # 3) Update the properties of some nodes and relationships
            print("3) Update Operations")

            node_result = session.run("""
                MATCH (p:Person {name:'Keanu Reeves'})
                SET p.nationality = 'Canadian'
                RETURN p.name AS name, p.nationality AS nationality
            """).single()

            if node_result:
                print(f"Updated node: name={node_result['name']}, nationality={node_result['nationality']}")

            rel_result = session.run("""
                MATCH (:Person {name:'Laurence Fishburne'})-[r:ACTED_IN]->(:Movie {title:'The Matrix'})
                SET r.roles = ['Morpheus']
                RETURN r.roles AS roles
            """).single()

            if rel_result:
                print(f"Updated relationship: roles={rel_result['roles']}\n")

            # 4) Find nodes based on a condition
            print("4) Find Nodes Based on Condition")
            result = session.run("""
                MATCH (p:Person)
                WHERE p.name STARTS WITH 'K'
                RETURN p.name AS name
                LIMIT 10
            """)

            found_any = False
            for i, record in enumerate(result, start=1):
                found_any = True
                print(f"Person {i}: {record['name']}")

            if not found_any:
                print("No matching nodes found.")

            print()

            # 5) Find relationships based on a condition
            print("5) Find Relationships Based on Condition")
            result = session.run("""
                MATCH (p:Person)-[r:ACTED_IN]->(m:Movie)
                WHERE m.title = 'The Matrix'
                RETURN p.name AS person, type(r) AS relation, m.title AS movie
                LIMIT 10
            """)

            found_any = False
            for i, record in enumerate(result, start=1):
                found_any = True
                print(f"Relationship {i}: {record['person']} -[{record['relation']}]-> {record['movie']}")

            if not found_any:
                print("No matching relationships found.")

            session.run("""
                MATCH (p:Person {name:'Demo Actor', demo:true})
                DETACH DELETE p
            """)

            print("\nNeo4j Task Finished")

    finally:
        driver.close()


if __name__ == "__main__":
    main()