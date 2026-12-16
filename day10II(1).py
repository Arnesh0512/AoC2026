input = """
#################################
#@#.....#@....#.#@......#@..#...#
#.#.###.#.#.#.#.#######.###.#.#.#
#.#.#...#.#.#...#...#...#...#.#.#
#.#.#####.#.#.###.#.#.###.#####.#
#.#.#...#.#.#.#.#.#.#...#.....#.#
#.#.#.#.#.#.###.#.#.###.#####.#.#
#.....#S#.#....S#.#....S#......S#
#################################

#########################################################################
#@....#@..#.#@#...#@....#@....#@#...#@....#@....#@....#@#...#@....#@....#
#.###.#.#.#.#.###.#####.#.#.#.#.###.#####.###.#.#.###.#.###.#####.###.#.#
#...#.#.#.#.#.#...#...#.#.#.#.#...#.#...#.#.#.#.#.#...#...#.#.....#...#.#
#.###.###.#.#.#.###.#.#.###.#.#.###.#.###.#.###.#.###.#.#.#.#.#####.#####
#.#..S#....S#....S#.#..S#...#S#....S#....S#....S#...#S#.#..S#....S#....S#
#########################################################################

#########################################
#@......#@#.....#@..#...#@......#@......#
###.###.#.#.###.#.#.#.#.#.#####.#.###.###
#...#.#.#.#.#...#.#.#.#.#.#.....#...#...#
#.###.#.#.#.#.#.#.###.#.#.#####.#.#####.#
#.#...#.#.#.#.#.#...#.#.#.....#.#.#...#.#
#.###.#.#.###.#.#.#.#.#########.#.#.###.#
#...#..S#.....#S#.#....S#......S#.#....S#
#########################################

#################################################
#@..............#@....#.........#@..#.......#...#
#.###############.###.#.#######.#.#.#.#.###.#.#.#
#.#.............#.#.#...#...#...#.#...#.#.#...#.#
#.#.#########.#.#.#.#####.#.#.###.#####.#.#####.#
#...#.#.....#.#.#.#...#...#.#...#.....#.#.....#.#
#.###.#.###.#.#.#.###.#.#######.#####.#.###.###.#
#.#...#.#.#.#.#.#.....#.#.......#.....#...#.....#
#.#.#.#.#.#.###.###.###.#.#######.#######.#.#####
#...#.#.#.#...#.#...#...#.#.....#.#.....#.#.....#
#######.#.###.#.#.###.###.###.#.#.#.#####.#######
#...#...#...#...#.#.#.#.....#.#.#...#.....#.....#
#.#.#.###.#.###.#.#.#.#####.#.#.###.#.#########.#
#.#...#.#.#.....#...#.......#.#.#.#.#.....#.....#
#######.#.#########.###########.#.#.#####.#.#####
#..............S#..............S#.......#......S#
#################################################

#################################################################################################
#@#.......#...#...#.......#.....................#@..#.....#...#...............#.....#...........#
#.#.#####.#.#.#.#.#.#####.#.#####.###############.#.#.###.#.#.#.###.#########.#.###.#.#.#######.#
#.#.....#...#...#...#...#.#.#...#.........#.....#.#...#...#.#...#...#...#...#...#.#.#.#.#...#...#
#.#####.#############.#.###.#.#.#########.#.###.#.#.#######.#####.#.#.#.###.#####.#.###.#.###.###
#.#...#.....#.......#.#.#.....#...#.....#...#.#.#.#.#.....#...#.#.#.#.#...#.......#.....#.#...#.#
#.#.#.#####.###.#####.#.#.#######.###.#####.#.#.#.#.#.###.###.#.#.###.###.#.#####.#######.#.###.#
#.#.#.....#.#...#.....#.....#...#...#.#...#...#.#.#.#...#...#...#.....#...#...#...#.......#...#.#
#.#.#####.#.#.#.#.###########.#.###.#.#.#.#.###.#.###.#####.###.#######.#####.#.###.#####.###.#.#
#.#.#...#...#.#.#.#...........#.#...#.#.#.#.#...#.....#.......#.#.....#.....#.#.....#...#...#.#.#
#.#.#.#.#####.###.#.###########.#.###.#.#.###.#.#######.#####.#.###.#.#####.###.#######.###.#.#.#
#.#.#.#...#.......#.#.#.........#.#...#.#.#...#.#.......#.....#.....#.....#...#.....#.....#.#...#
#.#.#.#####.#######.#.#.#########.#.###.#.#.###.#.###.###################.###.#####.#.#####.###.#
#...#.....#.#.......#.#.#...#...#.#...#.#.#...#.#.#...#.....#...#.........#...#...#.#.#...#...#.#
#.#######.#.#.#######.#.#.#.#.#.#.###.#.#.#.#.###.#####.###.#.#.#.#########.###.###.#.#.#.#.###.#
#.....#...#.#.#.......#.#.#...#...#...#.#.#.#...#.#.....#.#...#.#.#...#...#.#...#...#...#.#.#...#
#####.#.###.#.###.#####.#########.#.#.#.#.#####.#.#.#####.#####.#.#.#.#.#.#.###.#.#####.#.#.#.###
#...#.#.....#...#...#...#.......#...#.#.#.......#.#...#.......#.#.#.#...#.#...#...#...#.#.#...#.#
#.###.#.#######.#.#.#.###.#####.#####.#.#######.#.###.#.#######.#.#.#####.###.#.###.#.###.#####.#
#.#...#...#.#...#.#.#.#...#...#.#.....#.#.......#.....#.#.....#...#...#...#.#.#.....#.......#...#
#.#.#####.#.#.###.#.#.###.#.#.#.#####.#.#########.#####.#.###.#######.#.#.#.#.#############.###.#
#.#...#.....#.#...#...#...#.#.#.....#.#.#.......#.#...#...#.#...#...#.#.#...#...#.....#...#...#.#
#.###.#.#####.#.#######.###.#######.#.#.#.#####.#.#.###.###.#.###.#.#.#.###.###.#.###.#.#.###.#.#
#...#.#...#...#.........#.........#.#.#...#...#.#.#.........#...#.#...#.#...#.#.#...#...#...#.#.#
#.#.#.###.#.#.###########.###.###.#.#######.#.#.#.#############.#.#####.#.###.#.###.#######.#.#.#
#.#.#.#...#.#.#.....#...#.#.#.#...#.......#.#...#.#...#...#...#.....#...#.....#...#.#.....#.#.#.#
#.###.#.###.#.#.###.#.#.#.#.#.#.#########.#.###.#.#.#.#.#.#.#.#######.#.#########.#.#.###.#.#.#.#
#.#...#.#...#.#...#.#.#.#...#.#...#.....#.#...#.#...#...#...#.#.......#.#.......#.#.#.#.#.#.#.#.#
#.#.###.#.#######.#.#.#.###.#.#####.###.#.###.#.#############.#.#####.#########.#.#.#.#.#.#.#.#.#
#...#...#.......#.#.#.#...#.#.....#...#.....#.#.#.....#.....#...#.#...#.....#...#...#.#.....#...#
#.#########.###.#.#.#.###.#.#####.#.#######.#.#.#.#.###.#.#######.#.###.###.#.###.###.###########
#.#.......#...#...#.....#.#.....#...#...#.#...#.#.#...#.#.....#.....#...#.#.#.#.....#.....#.....#
#.#.#####.###.###########.###########.#.#.#####.#.###.#.#####.#.#####.###.#.#.#########.#.#.###.#
#.#...#.#...#.....#...#...#.........#.#.#.....#.#.#.#.......#.#...#.#.#...#.#.........#.#.#.#.#.#
#.###.#.###.#######.#.#.#.#.#######.#.#.#.#####.#.#.#########.###.#.#.#.#.#.#########.#.#.#.#.#.#
#.....#...#...#.....#...#.#.#.....#...#.#...#...#.#.....#.......#...#...#.#.....#.....#.#.....#.#
#######.#.###.#.#########.#.#####.#####.#.#.#.###.###.###.#####.###.#####.###.###.#######.#####.#
#...#...#.#.#.#...#...#...#.......#.....#.#...#.#...#...#...#.#...#...#.#...#...#.#.....#...#...#
#.#.#.###.#.#.###.#.#.###########.#.#########.#.###.###.###.#.#.#####.#.###.###.#.#.###.#####.#.#
#.#...#.....#...#...#.....#.......#.........#...#.#.....#...#...#.....#...#...#...#.#.........#.#
#.#############.#.#######.#.###############.###.#.#.#####.###.###.#######.###.#####.###########.#
#.#...#.......#.#...#...#.#...........#.#...#.#.#.#.#.....#.#.#.#.#...#.....#.....#.........#...#
#.#.#.#.#####.#.###.#.#.#.#.#########.#.#.###.#.#.#.#.#####.#.#.#.#.#.#.#########.#.#######.#.###
#...#...#...#.#...#...#.#...#.......#...#...#...#...#.#.........#.#.#.#...#.......#.#.......#.#.#
#.#######.###.###.#.#########.#####.#######.#.###.###.#.#########.#.#.###.#.#########.#######.#.#
#.#.....#...#...#.#.#...#...#...#.#.....#...#...#.#...#.#...#...#...#...#.#...#.......#...#...#.#
#.#.###.###.###.#.###.#.#.#.###.#.#####.#.#####.#.#.#####.#.#.#.#######.#.###.#####.###.###.###.#
#...#.........#.......#...#.....#.........#....S#.#.......#...#.............#.......#..........S#
#################################################################################################"""


input2 = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""

input = input.split("\n\n")

puzzle = []
for i in input:
    a = i.split("\n")
    n = grid_size = len(a)
    number_of_grid = (len(a[0])-1)//(n-1)
    
    collection = []
    for k in range(number_of_grid):
        lower = k*(n-1)
        upper = (k+1)*(n-1)
        grid = []
        for j in range(n):
            grid.append(a[j][lower:upper+1])
        collection.append(grid)
    
    puzzle.append(collection)







def path(parent,start_key,end_key):
    str = ""
    curr_key = end_key
    while(curr_key != start_key):
        next,move = parent[curr_key]
        curr_key = next
        str += move
    return str[::-1]  









from collections import deque

def solveBfs(grid,start,end,stop_at_end=True):
    rows = cols = len(grid)
    parent = [(-1,"") for i in range(rows*cols)]
    visited = [False for I in range(rows*cols)]
    distance = [-1 for I in range(rows*cols)]
    
    queue = deque()
    start_idx = start[0]*cols+start[1]
    end_idx = end[0]*cols+end[1]
    queue.append(start)
    directions = [(1,0,"D"), (-1,0,"U"), (0,1,"R"), (0,-1,"L")]
    visited[start_idx] = True
    distance[start_idx] = 0
    
    #Mark visited on insertion 
    while(queue):
        current = queue.popleft()
        if stop_at_end and current == end:
            break
        index = current[0]*cols+current[1]
        
        for dirX,dirY,move in directions:
            I,J = current[0]+dirX, current[1]+dirY
            idx = I*cols+J
            if (grid[I][J] == "#"):
                continue 
            if not visited[idx]:
                visited[idx] = True
                queue.append((I,J))
                parent[idx] = (index,move) 
                distance[idx] = distance[index]+1
                    
    return parent,distance


















import heapq

def solveDij(grid,start,end):
    rows = cols = len(grid)
    parent = [(-1,"") for i in range(rows*cols)]
    visited = [False for I in range(rows*cols)]
    distance = [99999 for I in range(rows*cols)]
    
    minheap = []
    start_idx = start[0]*cols+start[1]
    end_idx = end[0]*cols+end[1]
    heapq.heappush(minheap, (0,start))
    directions = [(1,0,"D"), (-1,0,"U"), (0,1,"R"), (0,-1,"L")]
    distance[start_idx] = 0
    
    #mark visited on removal
    while(minheap):
        par_distance, current = heapq.heappop(minheap)
        if current == end:
            break
        index = current[0]*cols+current[1]
        if visited[index]:
            continue
        visited[index] = True   
        
        for dirX,dirY,move in directions:
            I,J = current[0]+dirX, current[1]+dirY
            idx = I*cols+J
            if (grid[I][J] == "#"):
                continue 
            new_distance = par_distance+1    
            if not visited[idx] and new_distance<distance[idx]:
                heapq.heappush(minheap, (new_distance, (I,J)))
                parent[idx] = (index,move)
                distance[idx] = new_distance
                    
    return parent,distance



























def heuristic(grid,end):
    rows = cols = len(grid)
    h = [-1 for I in range(rows*cols)]
    for i in range(rows):
        for j in range(cols):
            idx = i*cols + j
            h[idx] = abs(i-end[0]) + abs(j-end[1])
            
    return h            



def solveAstar(grid,start,end):
    rows = cols = len(grid)
    parent = [(-1,"") for i in range(rows*cols)]
    visited = [False for I in range(rows*cols)]
    g = [99999 for I in range(rows*cols)]
    
    minheap = []
    start_idx = start[0]*cols+start[1]
    end_idx = end[0]*cols+end[1]
    
    h = heuristic(grid,end)
    g[start_idx] = 0
    
    heapq.heappush(minheap, (g[start_idx]+h[start_idx],g[start_idx],start))
    directions = [(1,0,"D"), (-1,0,"U"), (0,1,"R"), (0,-1,"L")]

    
    #mark visited on removal like dij
    while(minheap):
        f_par,g_par, current = heapq.heappop(minheap)
        if current == end:
            break
        index = current[0]*cols+current[1]
        if visited[index]:
            continue
        visited[index] = True   
        
        for dirX,dirY,move in directions:
            I,J = current[0]+dirX, current[1]+dirY
            idx = I*cols+J
            if (grid[I][J] == "#"):
                continue 
                
            new_g = g_par+1    
            if not visited[idx] and new_g<g[idx]:
                heapq.heappush(minheap, (new_g+h[idx],new_g, (I,J)))
                parent[idx] = (index,move)
                g[idx] = new_g
                    
    return parent,g
    
    














def solveAstar2(collection,start,end):
    def heu(state):
        return max(h[idx] for idx in state)
    
    rows = cols = len(collection[0])
    n = len(collection)
    start_idx = start[0]*cols+start[1]
    end_idx = end[0]*cols+end[1]
    
    parent = {}           #parent = [-1 for i in range(rows*cols)]
    visited = set()       #visited = [False for I in range(rows*cols)]
    g = {}                #g = [999999 for I in range(rows*cols)]
    minheap = []   
    
    start_state = tuple([start_idx]*n)     #start= ((1,1)
    end_state = tuple([end_idx]*n)         #end = (rows-2,cols-2)
    
    h = heuristic(collection[0], end)
    
    g[start_state] = 0
    parent[start_state] = ((),"")
    heapq.heappush(minheap, (g[start_state]+heu(start_state),g[start_state],start_state))
    
    directions = [(1,0,"D"), (-1,0,"U"), (0,1,"R"), (0,-1,"L")]
    next = [[[-1 for idx in range(rows*cols)] for dir in range(4)] for grid in range(n)]
    
    for grid in range(n):
        for dir,(dirX,dirY,move) in enumerate(directions):
            for i in range(1,rows-1):
                for j in range(1,cols-1):
                    nextI, nextJ = i+dirX,j+dirY
                    if (collection[grid][nextI][nextJ]) == "#":
                        nextI,nextJ = i,j
                    
                    current_idx = i*cols+j
                    next_idx = nextI*cols+nextJ   
                    next[grid][dir][current_idx] = next_idx
                    
    directions = [(dir,move) for dir,(X,Y,move) in enumerate(directions)]               

    
    while(minheap):
        f_par,g_par, current_state = heapq.heappop(minheap)
        
        if current_state == end_state:
            break
        if current_state in visited:          #if visited[index]:
            continue
        visited.add(current_state)
        
        for dir,move in directions:
            next_state = tuple([next[grid][dir][curr_idx] for grid,curr_idx in enumerate(current_state)])
            if (next_state == current_state):
                continue  
            new_g = g_par+1  
            
            if (next_state not in visited) and new_g<g.get(next_state,99999):
                new_f = new_g+heu(next_state)
                heapq.heappush(minheap, (new_f,new_g, next_state))
                parent[next_state] = (current_state,move)
                g[next_state] = new_g
      
    return parent,g
    
    
















def solveAstar3(collection,start,end):
    def heu(state):
        return max(h[grid][idx] for grid,idx in enumerate(state))
    
    rows = cols = len(collection[0])
    n = len(collection)
    start_idx = start[0]*cols+start[1]
    end_idx = end[0]*cols+end[1]
    
    parent = {}           #parent = [-1 for i in range(rows*cols)]
    visited = set()       #visited = [False for I in range(rows*cols)]
    g = {}                #g = [999999 for I in range(rows*cols)]
    minheap = []   
    
    start_state = tuple([start_idx]*n)     #start= ((1,1)
    end_state = tuple([end_idx]*n)         #end = (rows-2,cols-2)
    
    h = [solveBfs(grid,end,start,False)[1] for grid in collection]
    
    g[start_state] = 0
    parent[start_state] = ((),"")
    heapq.heappush(minheap, (g[start_state]+heu(start_state),g[start_state],start_state))
    
    directions = [(1,0,"D"), (-1,0,"U"), (0,1,"R"), (0,-1,"L")]
    next = [[[-1 for idx in range(rows*cols)] for dir in range(4)] for grid in range(n)]
    
    for grid in range(n):
        for dir,(dirX,dirY,move) in enumerate(directions):
            for i in range(1,rows-1):
                for j in range(1,cols-1):
                    nextI, nextJ = i+dirX,j+dirY
                    if (collection[grid][nextI][nextJ]) == "#":
                        nextI,nextJ = i,j
                    
                    current_idx = i*cols+j
                    next_idx = nextI*cols+nextJ   
                    next[grid][dir][current_idx] = next_idx
                    
    directions = [(dir,move) for dir,(X,Y,move) in enumerate(directions)]               

    
    while(minheap):
        f_par,g_par, current_state = heapq.heappop(minheap)
        
        if current_state == end_state:
            break
        if current_state in visited:          #if visited[index]:
            continue
        visited.add(current_state)
        
        for dir,move in directions:
            next_state = tuple([next[grid][dir][curr_idx] for grid,curr_idx in enumerate(current_state)])
            if (next_state == current_state):
                continue  
            new_g = g_par+1  
            
            if (next_state not in visited) and new_g<g.get(next_state,99999):
                new_f = new_g+heu(next_state)
                heapq.heappush(minheap, (new_f,new_g, next_state))
                parent[next_state] = (current_state,move)
                g[next_state] = new_g
      
    return parent,g










def solveDij2(collection,start,end):    
    rows = cols = len(collection[0])
    n = len(collection)
    start_idx = start[0]*cols+start[1]
    end_idx = end[0]*cols+end[1]
    
    parent = {}           #parent = [-1 for i in range(rows*cols)]
    visited = set()       #visited = [False for I in range(rows*cols)]
    distance = {}                #distance = [999999 for I in range(rows*cols)]
    minheap = []   
    
    start_state = tuple([start_idx]*n)     #start= ((1,1)
    end_state = tuple([end_idx]*n)         #end = (rows-2,cols-2)
    
    distance[start_state] = 0
    parent[start_state] = ((),"")
    heapq.heappush(minheap, (distance[start_state],start_state))
    
    directions = [(1,0,"D"), (-1,0,"U"), (0,1,"R"), (0,-1,"L")]
    next = [[[-1 for idx in range(rows*cols)] for dir in range(4)] for grid in range(n)]
    
    for grid in range(n):
        for dir,(dirX,dirY,move) in enumerate(directions):
            for i in range(1,rows-1):
                for j in range(1,cols-1):
                    nextI, nextJ = i+dirX,j+dirY
                    if (collection[grid][nextI][nextJ]) == "#":
                        nextI,nextJ = i,j
                    
                    current_idx = i*cols+j
                    next_idx = nextI*cols+nextJ   
                    next[grid][dir][current_idx] = next_idx
                    
    directions = [(dir,move) for dir,(X,Y,move) in enumerate(directions)]               

    
    while(minheap):
        par_distance, current_state = heapq.heappop(minheap)
        
        if current_state == end_state:
            break
        if current_state in visited:          #if visited[index]:
            continue
        visited.add(current_state)
        
        for dir,move in directions:
            next_state = tuple([next[grid][dir][curr_idx] for grid,curr_idx in enumerate(current_state)])
            if (next_state == current_state):
                continue  
                
            new_dist = par_distance+1  
            
            if (next_state not in visited) and new_dist<distance.get(next_state,99999):
                heapq.heappush(minheap, (new_dist, next_state))
                parent[next_state] = (current_state,move)
                distance[next_state] = new_dist
      
    return parent,distance










def solveBfs2(collection,start,end):    
    rows = cols = len(collection[0])
    n = len(collection)
    start_idx = start[0]*cols+start[1]
    end_idx = end[0]*cols+end[1]
    
    parent = {}           #parent = [-1 for i in range(rows*cols)]
    visited = set()       #visited = [False for I in range(rows*cols)]
    distance = {}                #distance = [999999 for I in range(rows*cols)]
    queue = deque()   
    
    start_state = tuple([start_idx]*n)     #start= ((1,1)
    end_state = tuple([end_idx]*n)         #end = (rows-2,cols-2)
    
    distance[start_state] = 0
    parent[start_state] = ((),"")
    queue.append(start_state)
    visited.add(start_state)
    
    directions = [(1,0,"D"), (-1,0,"U"), (0,1,"R"), (0,-1,"L")]
    next = [[[-1 for idx in range(rows*cols)] for dir in range(4)] for grid in range(n)]
    
    for grid in range(n):
        for dir,(dirX,dirY,move) in enumerate(directions):
            for i in range(1,rows-1):
                for j in range(1,cols-1):
                    nextI, nextJ = i+dirX,j+dirY
                    if (collection[grid][nextI][nextJ]) == "#":
                        nextI,nextJ = i,j
                    
                    current_idx = i*cols+j
                    next_idx = nextI*cols+nextJ   
                    next[grid][dir][current_idx] = next_idx
                    
    directions = [(dir,move) for dir,(X,Y,move) in enumerate(directions)]               

    
    while(queue):
        current_state = queue.popleft()
        
        if current_state == end_state:
            break
        
        for dir,move in directions:
            next_state = tuple([next[grid][dir][curr_idx] for grid,curr_idx in enumerate(current_state)])
            if (next_state == current_state):
                continue  
            
            if (next_state not in visited):
                queue.append(next_state)
                visited.add(next_state)
                parent[next_state] = (current_state,move)
                distance[next_state] = distance[current_state]+1
      
    return parent,distance









for solver in [solveBfs, solveDij, solveAstar]:
    product = 1    
    for collection in puzzle:
        cost_collection = 0
        for grid in collection:
            rows = len(grid)
            cols = len(grid[0])
            start = (1,1)
            end = (rows-2,cols-2)
            
            parent,distance = solver(grid,start,end)
            
            start_idx = start[0]*cols+start[1]
            end_idx = end[0]*cols+end[1]
            
            cost = distance[end_idx]    
            route = path(parent,start_idx,end_idx)         
            
            print(route,cost)
            cost_collection += cost
        product *= cost_collection      
        print()         
    print(product)    
    print()




for solver in [solveAstar3, solveAstar2, solveBfs2, solveDij2]:
    product = 1    
    for collection in puzzle:
        rows = cols = len(collection[0])
        n = len(collection)
        start = (1,1)
        end = (rows-2,cols-2)
        
        parent,distance = solver(collection,start,end)
        
        start_idx = start[0]*cols+start[1]
        end_idx = end[0]*cols+end[1]
        start_state = tuple([start_idx]*n)
        end_state = tuple([end_idx]*n)
        
        route = path(parent,start_state,end_state)                
        cost = distance[end_state]        
    
    
        print(route,cost)
        product *= cost
    print(product)    
    print()


    