function verif_limit_board(x : number, y : number, lenght_board : number) : boolean{
    if (0 <= x && x < lenght_board && 0 <= y && y < lenght_board){
        return true;
    }
    else{
        return false;
    }
}

function get_neighbor(x_ : number, y_ : number, lenght_board : number) : number[][]{
    let neighbor : number[][] = [];
    if(verif_limit_board(x_-1, y_, lenght_board)){
        neighbor.push([x_-1, y_]);
    }
    if(verif_limit_board(x_, y_+1, lenght_board)){
        neighbor.push([x_, y_+1]);
    }
    if(verif_limit_board(x_+1, y_, lenght_board)){
        neighbor.push([x_+1, y_]);
    }
    if(verif_limit_board(x_, y_-1, lenght_board)){
        neighbor.push([x_, y_-1]);
    }
    return neighbor;
}

function init_board() : number[][]{
    let board : number[][] = [];
    const N: number = parseInt(readline());
    for (let i = 0; i < N; i++) {
        var inputs: string[] = readline().split(' ');
        let row : number[] = [];
        for (let j = 0; j < N; j++) {
            const elevation: number = parseInt(inputs[j]);
            row.push(elevation);
        }
        board.push(row);
    }
    return board;
}

function get_middle_cell(lenght_board : number): number[]{
    const get_coor = (n : number):number[] => [Math.floor((n-1)/2), Math.floor((n-1)/2)];
    return get_coor(lenght_board);
}

function verif_is_array_is_in_array(sub_array : number[], array : number[][]) : boolean{
    for(let i = 0; i< array.length; i++){
        if(sub_array[0] === array[i][0] && sub_array[1] === array[i][1]){
            return true;
        }
    }
    return false;
}

function found_short_path(intial_pos : number[], board : number[][]) : number[][]{
    //BFS algo to find the most shortest path
    let empty_path : number[][] = []
    let queue : number[][][] = []; // [[[1,2],...]] list of path that contient list of cell with couple of x,y
    queue.push([intial_pos]);
    let visited_node : number[][] = []; // [[1,2], ...] list  of couple of cell already visited 
    visited_node.push(intial_pos);

    while(queue.length > 0){
        let first_path : number[][] = queue.shift();
        let length_first_path : number = first_path.length;
        if((first_path[length_first_path-1][0] === 0 || first_path[length_first_path-1][0] === board.length -1) && (first_path[length_first_path-1][1] === 0 || first_path[length_first_path-1][1] === board.length - 1)){
            return first_path;
        }

        //get child
        let child_node : number[][] = get_neighbor(first_path[length_first_path-1][0], first_path[length_first_path-1][1], board.length);
        for(let cell of child_node){
            let level_surround_parent : number = board[first_path[length_first_path-1][0]][first_path[length_first_path-1][1]];
            let level_surround_child : number = board[cell[0]][cell[1]];
            let diff_level = level_surround_parent - level_surround_child;
            if(Math.abs(diff_level) > 1){
                continue;
            }
            if(verif_is_array_is_in_array(cell, visited_node) == false){
                queue.push([...first_path,cell]);
                visited_node.push(cell);
            }
        }
    }
    return empty_path
}

// init
let board: number[][] = init_board();
let short_path : number[][] = found_short_path(get_middle_cell(board.length), board);
let empty = short_path.length === 0;
// Write an answer using console.log()
// To debug: console.error('Debug messages...');
if(empty === true){
    console.log('no');
}
else{
    console.log('yes');
}


