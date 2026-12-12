from ursina import *

class VoxelWorld(Entity):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.voxels = {}  # (x, y, z) -> Entity

    def generate_chunk(self, chunk_x, chunk_z, generator, chunk_size=16):
        """Generate a 16x16 surface chunk using the terrain generator."""
        start_x = chunk_x * chunk_size
        start_z = chunk_z * chunk_size

        for lx in range(chunk_size):
            for lz in range(chunk_size):
                wx = start_x + lx
                wz = start_z + lz
                height = generator.get_height(wx, wz)

                # Height-based color so hills and craters are readable
                h = (height - (generator.base_height - 10)) / 20
                h = max(0.0, min(1.0, h))

                voxel_color = color.Color(0.15 + 0.6 * h, 0.15 + 0.6 * h, 0.2 + 0.55 * h, 1.0)
                
                self.place_voxel((wx, height, wz), color=voxel_color)

    def place_voxel(self, position, color=color.white):
        pos = tuple(int(round(c)) for c in position)
        if pos in self.voxels:
            return None

        voxel = Entity(
            parent=scene,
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