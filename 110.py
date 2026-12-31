class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) {
        int n = grid.size();
        int m = grid[0].size(0);
        queue<pair<pair<int,int>,int>>q;
        vector<vector<int>> vis;
        for(int i = 0 ;i<n;i++){
            if(grid[i][j]==2){
                q.push({{i,j},0});
                vis[i][j] =2;

            })
        }
        
        
    }
};
