######################################################################################
##                       Contributing to AlgorithmVisualizer.                       ##
######################################################################################
  
  First of all, thank you for your interest in contributing to this repository!
  
  This guide will walk you throigh adding a new algorithm or data structure while 
  keeping our existing architecture intact.

--- 
## Development Setup.

``` bash

  # Clone and Install Everything.
  git clone https://github.com/jossseluuu/AlgorithmVisualizer.git
  cd AlgorithmVisualizer

  ## Start a Virtual Environment.
  python -m venv venv
  venv/Scripts/activate        ## Windows.
  source venv/bin/activate     ## IOS.

  ## Install all Python and Node Dependencies.
  npm run setup
  cp .env.example .env

  ## Start the Backend (port: 5000) and Frontend (port: 3000).
  npm run dev

```

---
## Adding a New Sorting Algorithm.

  ### 1. Create the Algorithm File.
    'backend/algorithms/sorting/YOURNEWALGORITHM.py'
   
   Every sorting algorithm follows the same snapshot contract:

    ``` python
    from typing import List, Dict, Any

    def yourAlgorithm(array: List[int])-> List[Dict[str, Any]]:
        snapshots = []
        arr = array.copy()
        sorted_indices = set()
        stats = {
            "comparisons": 0,
            "swaps": 0
        }
        
        def _snapshot(comparing=[], swapping=[], pivot=[], step=""):
            snapshots.append({
            "array": arr.copy(),
            "comparing": list(comparing),
            "swapping": list(swapping),
            "sorted": list(sorted_indices),
            "pivot": list(pivot),
            "step": step,
            "comparisons": stats["comparisons"],
            "swaps": stats["swaps"],
            })
        
        ## -- Your Algorithm Logic Here --
        ## You need to call _snapshot() at every singnificant operation.

        _shapshot(step="Array is sorted!")
        return snapshots
    ```

    **Rules:**
      - 'comparing' >>> indices being read or compared (shown in amber).
      - 'swapping' >>> indices being written or moved (shown in red).
      - 'sorted' >>> indices in their final position (shown in green).
      - 'pivot' >>> pivot index for Quick Sort variants or other algorithms (shown in purple).

      - Emit at least one snapshot per comparison and per swap.
      - The las snapshot must have the array in sorted order.


  ### 2. Register the Algorithm in the Route.
    'backend/routes/sorting.py'
    
    ``` python
    from algorithms.sorting.YOURNEWALGORITHM import yourAlgorithm

    ALGORITHMS={
        # Existing entries.
        # ...
        "yourAlgorithm": (yourAlgorithm, "O(?)", "O(?)", True, "Your Algorithm Name"),
    }
    ```

    The tuple is '(function, timeComplexity, spaceComplexiti, stable, displayName)'

  ### 3. Add it to the frontend selector.
    'frontend/src/pages/SortingPage.jsx'

    ``` jsx
    const ALGORITHMS = [
        # Existing entries.
        # ...
        {id: 'yourAlgorithm', name: 'Your Algorithm Name', time: 'O(?)'},
    ]
    ```
  ### 3. Verify.

    ``` bash
    curl -X POST http://localhost:5000/api/sorting/run \ 
    -H "Content-Type: application/json" \ 
    -d '{"algorithm": "yourAlgorithm", "array":[5,3,8,1,9,2]}'
    ```

    The last snapshot's 'array' field must equal '[1,3,5,6,8,9]'.
 
---
## Adding a New Pathfinding Algorithm.

  ### 1. Create the Algorithm File.
    'backend/algorithms/pathfinding/YOURNEWALGORITHM.py' 

    ``` python
    from typing import List, Dict, Any, Tuple

    def yourAlgorithm(
        grid: List[List[int]],
        start: Tuple[int, int],
        end: Tuple[int, int]
    ) -> List[Dict[str, Any]]:
        snapshots = []
        #...

        def _snapshot(current=None, found=False, path=[], step"", visitedList=[], frontierList=[]):
            snapshots.append({
                "visited": list(visitedList),
                "frontier": list(frontierList),
                "path": list(path),
                "current": f"{current[0]},{current[1]},if current else"",
                "found": found,
                "step": step,
            })
        # Cell keys are "row, col" strings, example: "2, 3"
        # grid[r][c] 
        #      == 0 >>> passable, 
        #      == 1 >>> wall,

        return snapshots
    ``` 


  ### 2. Register in the Route.
    'backend/routes/pathfinding.py' 

    ``` python
    from algorithms.pathfinding.yourAlgorithm import yourAlgorithm

    ALGORITHMS = {
        # Existing entries.
        # ...
        "yourAlgorithm": (yourAlgorithm, "O(?)", "O(?)", True, False, "Yout Algorithm Name"),
    }
    ``` 

    Tuple: '(function, timeComplexity, spaceComplexity, optimal, weighted, displayName)'.

  ### 3. Add to Frontend.
    'frontend/src/pages/PathfindingPage.jsx'

    ``` jsx
    const ALGORITHMS = [
        # Existing entries.
        # ...
        {id: 'yourAlgorithm', name:'Your Algorithm Name', time: 'O(?)'},       
    ]
    ``` 

---
## Adding a New Data Structure.

  ### 1. Create the Data Structure File.
    'backend/algorithms/dataStructures/YOURNEWSTRUCTURE.py' 

    Each Snapshot must Include:
      - 'nodes' >>> list of '{id, value, x, y, state}' objects.
      - 'edges' >>> list of '{from, to}' objects (use node 'id' values).
      - 'step' >>> human-readable description.
      - 'highlightPath' >>> list of node ids to highlight the active traversal path.

    Node States:
      "default",
      "active",
      "found",
      "deleted"

    The backend is responsible for computing 'x, y' coordinates. Use the in-order traversal counter
    pattern from [bst.py](backend/algorithms/dataStructures/bst.py) as reference.

    
  ### 2. Create a React Renderer.
    'frontend/src/components/structures/YourRenderer.jsx'

    The renderer receives 'snapshot' (one snapshot object) and renders it as an SVG. Use [BSTRenderer.jsx]
    (frontend/src/components/structures/BSTRenderer.jsx) as reference.

    
  ### 3. Wire up the Router.
    'frontend/src/components/structures/YourRenderer.jsx'

    ```jsx
    import yourRenderer from './yourRenderer';

    export default function StructureCanvas({structure, snapshot}){
        # Existing entries.
        # ...
        if(structure === 'yourStructure') return <yourRenderer snapshot={snapshot}/>;
    }
    ```

  ### 4. Register in the Route.
    'backend/routes/structures.py'

    Add a new 'elif structure == "yourStructure":' block.

  ### 5. Add to the Frontend Page.
    'frontend/src/pages/StructuresPage.jsx'

    Add an entry to the 'STRUCTURES' array.

---
## Code Style

  1. **Python:** PEP 9, type hints on public functions, no external algorithm libraries.
  2. **JavaScript:** Functional React (hooks only), no class components, no external animation libraries.
  3. **CSS:** Custom properties only, no new utility classes, no Tailwind.
  4. **Colors:** Only from the Paper & Ink palette defined in 'global.css'.
  5. **No 'console.log'** in committed code.


---
## Pull request checklist
  - [ ] Algorithm produces correct output on at least 3 test cases.
  - [ ] Snapshot contract matches the format described above.
  - [ ] Frontend selector updated.
  - [ ] No new dependencies added to 'requirements.txt' or 'package.json' without discussion.
  - [ ] 'npm run build' passes with no errors.
  - [ ] 'python app.py' starts without errors.