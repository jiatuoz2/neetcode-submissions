class Solution:
    def findPath(self, airport: str, explore: defaultdict(int), edges: defaultdict(list), path: list, last: str):
        explore[(last, airport)] -= 1

        for i, to in enumerate(edges[airport]):
            if explore[(airport, to)]:
                self.findPath(to, explore, edges, path, airport) 
        
        path.append(airport) 
            
        return

    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        edges = defaultdict(list) 
        explore = defaultdict(int) 

        for ticket in tickets:
            explore[(ticket[0], ticket[1])] += 1

            from_i = ticket[0]
            to_i = ticket[1] 
            edges[from_i].append(to_i) 

        # sort edges
        for destinations in edges.values(): 
            destinations.sort()
        
        # dfs 
        path = [] 
        start_airport = "JFK"
        explore[("", "JFK")] = 1
        self.findPath(start_airport, explore, edges, path, "")
        return path[::-1]
