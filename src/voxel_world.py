from ursina import *

class VoxelWorld(Entity):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.voxels = {}  # (x, y, z) -> Entity

    def place_voxel(self, position, color=color.white):
        pos = tuple(int(round(c)) for c in position)
        if pos in self.voxels:
            return None

        voxel = Entity(
            parent=self,
            model='cube',
            position=pos,
            texture='white_cube',
            color=color,
            collider='box'
        )
        self.voxels[pos] = voxel
        return voxel

    def destroy_voxel(self, position):
        pos = tuple(int(round(c)) for c in position)
        if pos in self.voxels:
            destroy(self.voxels[pos])
            del self.voxels[pos]
            return True
        return False

    def get_voxel(self, position):
        pos = tuple(int(round(c)) for c in position)
        return self.voxels.get(pos)