
import json, math
import maya.cmds as cmds

def getPoints(vertices):

    points = []

    for v in cmds.ls(vertices, fl=1):
        points.append(cmds.xform(v, q=1, t=1, ws=1))

    return orderPointsCCW(points)

def orderPointsCCW(points):
    # https://stackoverflow.com/questions/73683410/sort-vertices-of-a-convex-polygon-in-clockwise-or-counter-clockwise
    lowest = min(points, key=lambda x:(x[2], x[0]))
    ordered_points = sorted(points, key=lambda x:math.atan2(x[2]-lowest[2], x[0]-lowest[0]) + 2 * math.pi)

    return ordered_points

def run():
    
    data = {}
    # CAMERA
    cam = cmds.ls('camera*')[0]

    aperture = cmds.getAttr("%s.horizontalFilmAperture" % cam)
    focal_length = cmds.getAttr("%s.focalLength" % cam)
    # calculate FOV
    fov_radians = 2 * math.atan((aperture * 0.5) / (focal_length * 0.03937))

    print(cmds.xform(cam, q=1, roo=1))

    data['camera'] = {
        'fov': math.degrees(fov_radians),
        'matrix': cmds.xform(cam, q=1, m=1, ws=1),
    }
    # NAVMESH
    navmesh = cmds.ls('navmesh')[0]
    if navmesh:
        data['navmesh'] = getNavMesh(navmesh)
    else:
        cmds.error("Coudn't find navmesh.")
    # SPAWN POINTS
    spawns = list(cmds.ls('spawn*', tr=1))
    if spawns:
        for s in spawns:
            data.setdefault('spawns', []).append(getSpawn(s))
    else:
        cmds.warning("Couldn't find spawn points, skipping." )
    # OBSTACLES
    obstacles = list(cmds.ls('obstacle*', tr=1))
    if obstacles:
        for o in obstacles:
            data.setdefault('obstacles', []).append(getObstacle(o))
    else:
        cmds.warning("Couldn't find obstacles, skipping." )
    # TRIGGERS
    triggers = list(cmds.ls('trigger*', tr=1))
    if triggers:
        for t in triggers:
            data.setdefault('triggers', []).append(getTrigger(t))
    else:
        cmds.warning("Couldn't find triggers, skipping." )
    # ROADS
    roads = list(cmds.ls('road*', tr=1))
    if roads:
        for r in roads:

            road = []

            for x in range(20):
                road.append(cmds.pointOnCurve(r, p=1, top=1, parameter=x / 20))

            data.setdefault('roads', []).append(road)
    # SAVE JSON
    saveFile(data)

def getNavMesh(mesh):

    polys = []

    for f in cmds.filterExpand(f'{mesh}.f[*]', sm=34):

        vertices = cmds.polyListComponentConversion(f, ff=1, tv=1)
        ordered_points = getPoints(vertices)
        ordered_points.reverse()
        polys.append(ordered_points)
        
    return polys

def getObstacle(mesh):

    vertices = cmds.ls(f'{mesh}.vtx[*]', fl=1)
    ordered_points = getPoints(vertices)
    # ordered_points.reverse()

    return ordered_points

def getTrigger(mesh):

    vertices = cmds.ls(f'{mesh}.vtx[*]', fl=1)

    return {
        'points': getPoints(vertices),
        'type': 'stop',
    }

def getSpawn(loc):
    return cmds.xform(loc, q=1, t=1, ws=1)

def saveFile(data, path="C:/Users/charl/Documents/Scripts/portfolio/public/stage.json"):
    with open(path, "w") as file:
        json.dump(data, file, indent=4)

run()
