from isaaclab.sim.spawners import SpawnerCfg, spawn_spawner_from_spec
from isaaclab.sim.schemas import UsdFileCfg
from isaaclab.terrains import TerrainGeneratorCfg,HfUniformDiscreteObstaclesTerrainCfg
import omni.replicator.core as rep
from isaaclab.utils.assets import get_assets_root_path


def add_semantic_label():
    ground_plane = rep.get.prims("/World/GroundPlane")
    with ground_plane:
    # Add a semantic label
        rep.modify.semantics([("class", "floor")])

def create_obstacle_sparse_env():
    add_semantic_label()
    # Terrain
    terrain_cfg = TerrainGeneratorCfg(
            seed=0,
            size=(50, 50),
            color_scheme="height",
            sub_terrains={"t1": HfUniformDiscreteObstaclesTerrainCfg(
                seed=0,
                size=(50, 50),
                obstacle_width_range=(0.5, 1.0),
                obstacle_height_range=(1.0, 2.0),
                num_obstacles=100 ,
                obstacles_distance=2.0,
                border_width=5,
                avoid_positions=[[0, 0]]
            )},
        )

    terrain_spawner_cfg = SpawnerCfg(
        prim_path="/World/obstacleTerrain",
        spawn=terrain_cfg,
    )
    spawn_spawner_from_spec(terrain_spawner_cfg)

def create_obstacle_medium_env():
    add_semantic_label()
    # Terrain
    terrain_cfg = TerrainGeneratorCfg(
            seed=0,
            size=(50, 50),
            color_scheme="height",
            sub_terrains={"t1": HfUniformDiscreteObstaclesTerrainCfg(
                seed=0,
                size=(50, 50),
                obstacle_width_range=(0.5, 1.0),
                obstacle_height_range=(1.0, 2.0),
                num_obstacles=200,
                obstacles_distance=2.0,
                border_width=5,
                avoid_positions=[[0, 0]]
            )},
        )

    terrain_spawner_cfg = SpawnerCfg(
        prim_path="/World/obstacleTerrain",
        spawn=terrain_cfg,
    )
    spawn_spawner_from_spec(terrain_spawner_cfg)


def create_obstacle_dense_env():
    add_semantic_label()
    # Terrain
    terrain_cfg = TerrainGeneratorCfg(
            seed=0,
            size=(50, 50),
            color_scheme="height",
            sub_terrains={"t1": HfUniformDiscreteObstaclesTerrainCfg(
                seed=0,
                size=(50, 50),
                obstacle_width_range=(0.5, 1.0),
                obstacle_height_range=(1.0, 2.0),
                num_obstacles=400,
                obstacles_distance=2.0,
                border_width=5,
                avoid_positions=[[0, 0]]
            )},
        )

    terrain_spawner_cfg = SpawnerCfg(
        prim_path="/World/obstacleTerrain",
        spawn=terrain_cfg,
    )
    spawn_spawner_from_spec(terrain_spawner_cfg)

def create_warehouse_env():
    add_semantic_label()
    assets_root_path = get_assets_root_path()
    usd_path = assets_root_path+"/Isaac/Environments/Simple_Warehouse/warehouse.usd"
    warehouse_cfg = UsdFileCfg(usd_path=usd_path)
    warehouse_spawner_cfg = SpawnerCfg(
        prim_path="/World/Warehouse",
        spawn=warehouse_cfg,
    )
    spawn_spawner_from_spec(warehouse_spawner_cfg)


def create_warehouse_forklifts_env():
    add_semantic_label()
    assets_root_path = get_assets_root_path()
    usd_path = assets_root_path+"/Isaac/Environments/Simple_Warehouse/warehouse_with_forklifts.usd"
    warehouse_cfg = UsdFileCfg(usd_path=usd_path)
    warehouse_spawner_cfg = SpawnerCfg(
        prim_path="/World/Warehouse",
        spawn=warehouse_cfg,
    )
    spawn_spawner_from_spec(warehouse_spawner_cfg)

def create_warehouse_shelves_env():
    add_semantic_label()
    assets_root_path = get_assets_root_path()
    usd_path = assets_root_path+"/Isaac/Environments/Simple_Warehouse/warehouse_multiple_shelves.usd"
    warehouse_cfg = UsdFileCfg(usd_path=usd_path)
    warehouse_spawner_cfg = SpawnerCfg(
        prim_path="/World/Warehouse",
        spawn=warehouse_cfg,
    )
    spawn_spawner_from_spec(warehouse_spawner_cfg)

def create_full_warehouse_env():
    add_semantic_label()
    assets_root_path = get_assets_root_path()
    usd_path = assets_root_path+"/Isaac/Environments/Simple_Warehouse/full_warehouse.usd"
    warehouse_cfg = UsdFileCfg(usd_path=usd_path)
    warehouse_spawner_cfg = SpawnerCfg(
        prim_path="/World/Warehouse",
        spawn=warehouse_cfg,
    )
    spawn_spawner_from_spec(warehouse_spawner_cfg)

def create_hospital_env():
    add_semantic_label()
    assets_root_path = get_assets_root_path()
    usd_path = assets_root_path+"/Isaac/Environments/Hospital/hospital.usd"
    hospital_cfg = UsdFileCfg(usd_path=usd_path)
    hospital_spawner_cfg = SpawnerCfg(
        prim_path="/World/Hospital",
        spawn=hospital_cfg,
    )
    spawn_spawner_from_spec(hospital_spawner_cfg)

def create_office_env():
    add_semantic_label()
    assets_root_path = get_assets_root_path()
    usd_path = assets_root_path+"/Isaac/Environments/Office/office.usd"
    office_cfg = UsdFileCfg(usd_path=usd_path)
    office_spawner_cfg = SpawnerCfg(
        prim_path="/World/Office",
        spawn=office_cfg,
    )
    spawn_spawner_from_spec(office_spawner_cfg)