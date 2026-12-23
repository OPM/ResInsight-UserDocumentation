from __future__ import annotations
from rips.pdmobject import PdmObjectBase
import PdmObject_pb2
import grpc
from enum import StrEnum
from typing import Optional, Dict, List, Tuple, Type

class AutoWellShutIn(StrEnum):
    SHUT = "SHUT"
    STOP = "STOP"

class BetaFactorType(StrEnum):
    UserDefinedBetaFactor = "UserDefinedBetaFactor"
    FractureBetaFactor = "FractureBetaFactor"

class CombineMode(StrEnum):
    AND = "AND"
    OR = "OR"

class CompdatExportType(StrEnum):
    TRANSMISSIBILITIES = "TRANSMISSIBILITIES"
    WPIMULT_AND_DEFAULT_CONNECTION_FACTORS = "WPIMULT_AND_DEFAULT_CONNECTION_FACTORS"

class CompletionExportSplit(StrEnum):
    UNIFIED_FILE = "UNIFIED_FILE"
    SPLIT_ON_WELL = "SPLIT_ON_WELL"

class CompletionType(StrEnum):
    ICD = "ICD"
    ICV = "ICV"
    AICD = "AICD"
    SICD = "SICD"
    UNDEFINED = "UNDEFINED"

class CompsegsSegmentNumber(StrEnum):
    AssignedBySimulator = "AssignedBySimulator"
    Exported = "Exported"

class ConductivityType(StrEnum):
    InfiniteConductivity = "InfiniteConductivity"
    FiniteConductivity = "FiniteConductivity"
    FiniteConductivityInfiniteWellPI = "FiniteConductivityInfiniteWellPI"

class ControlMode(StrEnum):
    ORAT = "ORAT"
    WRAT = "WRAT"
    GRAT = "GRAT"
    LRAT = "LRAT"
    RESV = "RESV"
    BHP = "BHP"
    THP = "THP"

class CrossSectionType(StrEnum):
    CS_WELL_PATH = "CS_WELL_PATH"
    CS_SIMULATION_WELL = "CS_SIMULATION_WELL"
    CS_POLYLINE = "CS_POLYLINE"
    CS_AZIMUTHLINE = "CS_AZIMUTHLINE"
    CS_POLYGON = "CS_POLYGON"

class DepthType(StrEnum):
    MEASURED_DEPTH = "MEASURED_DEPTH"
    TRUE_VERTICAL_DEPTH = "TRUE_VERTICAL_DEPTH"
    PSEUDO_LENGTH = "PSEUDO_LENGTH"
    CONNECTION_NUMBER = "CONNECTION_NUMBER"
    TRUE_VERTICAL_DEPTH_RKB = "TRUE_VERTICAL_DEPTH_RKB"

class DepthUnit(StrEnum):
    UNIT_METER = "UNIT_METER"
    UNIT_FEET = "UNIT_FEET"
    UNIT_NONE = "UNIT_NONE"

class DrillingType(StrEnum):
    STANDARD = "STANDARD"
    EXTENDED = "EXTENDED"
    ACID_JETTING = "ACID_JETTING"

class ExtractionType(StrEnum):
    TVT = "TVT"
    TST = "TST"

class FilterCakePressureDrop(StrEnum):
    None_ = "None"
    Relative = "Relative"
    Absolute = "Absolute"

class FilterMode(StrEnum):
    INCLUDE = "INCLUDE"
    EXCLUDE = "EXCLUDE"

class FloodingType(StrEnum):
    WATER_FLOODING = "WATER_FLOODING"
    GAS_FLOODING = "GAS_FLOODING"
    USER_DEFINED = "USER_DEFINED"

class FlowTracerSelectionMode(StrEnum):
    FLOW_TR_INJ_AND_PROD = "FLOW_TR_INJ_AND_PROD"
    FLOW_TR_PRODUCERS = "FLOW_TR_PRODUCERS"
    FLOW_TR_INJECTORS = "FLOW_TR_INJECTORS"
    FLOW_TR_BY_SELECTION = "FLOW_TR_BY_SELECTION"

class FractureOrientation(StrEnum):
    Longitudinal = "Longitudinal"
    Transverse = "Transverse"
    Azimuth = "Azimuth"

class FractureWidthType(StrEnum):
    UserDefinedWidth = "UserDefinedWidth"
    FractureWidth = "FractureWidth"

class GasInflowEq(StrEnum):
    STD = "STD"
    R_G = "R-G"
    P_P = "P-P"
    GPP = "GPP"

class GeoMechResultPosition(StrEnum):
    NODAL = "NODAL"
    ELEMENT_NODAL = "ELEMENT_NODAL"
    INTEGRATION_POINT = "INTEGRATION_POINT"
    ELEMENT_NODAL_FACE = "ELEMENT_NODAL_FACE"
    FORMATION_NAMES = "FORMATION_NAMES"
    ELEMENT = "ELEMENT"
    WELLPATH_DERIVED = "WELLPATH_DERIVED"
    DIFFERENTIALS = "DIFFERENTIALS"

class GeometryType(StrEnum):
    FULL_3D = "FULL_3D"
    PROJECTED_TO_PLANE = "PROJECTED_TO_PLANE"

class GroupingMode(StrEnum):
    FMU_FOLDER_MODE = "FMU_FOLDER_MODE"
    EVEREST_FOLDER_MODE = "EVEREST_FOLDER_MODE"
    None_ = "None"
    RESINSIGHTOPM_FOLDER_MODE = "RESINSIGHTOPM_FOLDER_MODE"

class HydrostaticDensity(StrEnum):
    SEG = "SEG"
    AVG = "AVG"

class LengthAndDepth(StrEnum):
    INC = "INC"
    ABS = "ABS"

class LgrSplitType(StrEnum):
    LGR_PER_CELL = "LGR_PER_CELL"
    LGR_PER_COMPLETION = "LGR_PER_COMPLETION"
    LGR_PER_WELL = "LGR_PER_WELL"

class MeshMode(StrEnum):
    FULL_MESH = "FULL_MESH"
    FAULTS_MESH = "FAULTS_MESH"
    NO_MESH = "NO_MESH"

class MultipleFracturesAction(StrEnum):
    APPEND_FRACTURES = "APPEND_FRACTURES"
    REPLACE_FRACTURES = "REPLACE_FRACTURES"

class NameConflictPolicy(StrEnum):
    FAIL = "FAIL"
    AUTO_RENAME = "AUTO_RENAME"
    OVERWRITE = "OVERWRITE"

class NameSetting(StrEnum):
    FULL_CASE_NAME = "FULL_CASE_NAME"
    SHORT_CASE_NAME = "SHORT_CASE_NAME"
    CUSTOM_NAME = "CUSTOM_NAME"

class NonDarcyFlowType(StrEnum):
    None_ = "None"
    Computed = "Computed"
    UserDefined = "UserDefined"

class NumberOfColumns(StrEnum):
    _1 = "1"
    _2 = "2"
    _3 = "3"
    _4 = "4"

class Orientation(StrEnum):
    Azimuth = "Azimuth"
    Longitudinal = "Longitudinal"
    Transverse = "Transverse"

class PercentileCalculationType(StrEnum):
    NearestObservationPercentile = "NearestObservationPercentile"
    HistogramEstimatedPercentile = "HistogramEstimatedPercentile"
    InterpolatedObservationPercentile = "InterpolatedObservationPercentile"

class PermeabilityType(StrEnum):
    UserDefinedPermeability = "UserDefinedPermeability"
    FractureConductivity = "FractureConductivity"

class PhaseSelection(StrEnum):
    PHASE_ALL = "PHASE_ALL"
    PHASE_OIL = "PHASE_OIL"
    PHASE_GAS = "PHASE_GAS"
    PHASE_WAT = "PHASE_WAT"

class Placement(StrEnum):
    AFTER_DATE = "AFTER_DATE"
    BEFORE_KEYWORD = "BEFORE_KEYWORD"
    AFTER_KEYWORD = "AFTER_KEYWORD"
    END_OF_DATE = "END_OF_DATE"

class PlacementType(StrEnum):
    CELL_FILTER = "CELL_FILTER"
    TWO_SURFACES = "TWO_SURFACES"
    SURFACE_AND_OFFSET = "SURFACE_AND_OFFSET"

class PorePressureReservoirSource(StrEnum):
    GRID = "GRID"
    LAS_FILE = "LAS_FILE"
    ELEMENT_PROPERTY_TABLE = "ELEMENT_PROPERTY_TABLE"
    USER_DEFINED = "USER_DEFINED"
    HYDROSTATIC = "HYDROSTATIC"
    DERIVED_FROM_K0FG = "DERIVED_FROM_K0FG"
    PROPORTIONAL_TO_SH = "PROPORTIONAL_TO_SH"
    UNDEFINED = "UNDEFINED"

class PorosityModelType(StrEnum):
    MATRIX_MODEL = "MATRIX_MODEL"
    FRACTURE_MODEL = "FRACTURE_MODEL"

class PressureDrop(StrEnum):
    H__ = "H--"
    HF_ = "HF-"
    HFA = "HFA"

class Property(StrEnum):
    UNDEFINED = "UNDEFINED"
    FACIES = "FACIES"
    LAYERS = "LAYERS"
    POROSITY = "POROSITY"
    PERMEABILITY_X = "PERMEABILITY_X"
    PERMEABILITY_Z = "PERMEABILITY_Z"
    INITIAL_PRESSURE = "INITIAL_PRESSURE"
    PRESSURE = "PRESSURE"
    STRESS = "STRESS"
    INITIAL_STRESS = "INITIAL_STRESS"
    STRESS_GRADIENT = "STRESS_GRADIENT"
    YOUNGS_MODULUS = "YOUNGS_MODULUS"
    POISSONS_RATIO = "POISSONS_RATIO"
    K_IC = "K_IC"
    PROPPANT_EMBEDMENT = "PROPPANT_EMBEDMENT"
    BIOT_COEFFICIENT = "BIOT_COEFFICIENT"
    K0 = "K0"
    FLUID_LOSS_COEFFICIENT = "FLUID_LOSS_COEFFICIENT"
    SPURT_LOSS = "SPURT_LOSS"
    TEMPERATURE = "TEMPERATURE"
    RELATIVE_PERMEABILITY_FACTOR = "RELATIVE_PERMEABILITY_FACTOR"
    PORO_ELASTIC_CONSTANT = "PORO_ELASTIC_CONSTANT"
    THERMAL_EXPANSION_COEFFICIENT = "THERMAL_EXPANSION_COEFFICIENT"
    IMMOBILE_FLUID_SATURATION = "IMMOBILE_FLUID_SATURATION"
    NET_TO_GROSS = "NET_TO_GROSS"
    POROSITY_UNSCALED = "POROSITY_UNSCALED"
    EQLNUM = "EQLNUM"
    PRESSURE_GRADIENT = "PRESSURE_GRADIENT"
    FORMATIONS = "FORMATIONS"

class PropertyDataType(StrEnum):
    UNKNOWN = "UNKNOWN"
    FLOAT = "FLOAT"
    DOUBLE = "DOUBLE"
    INTEGER = "INTEGER"

class PropertyType(StrEnum):
    DYNAMIC_NATIVE = "DYNAMIC_NATIVE"
    STATIC_NATIVE = "STATIC_NATIVE"
    SOURSIMRL = "SOURSIMRL"
    GENERATED = "GENERATED"
    INPUT_PROPERTY = "INPUT_PROPERTY"
    FORMATION_NAMES = "FORMATION_NAMES"
    ALLAN_DIAGRAMS = "ALLAN_DIAGRAMS"
    FLOW_DIAGNOSTICS = "FLOW_DIAGNOSTICS"
    INJECTION_FLOODING = "INJECTION_FLOODING"
    QUALITY_CONTROL = "QUALITY_CONTROL"

class ReferenceMdType(StrEnum):
    GridEntryPoint = "GridEntryPoint"
    UserDefined = "UserDefined"

class RowsPerPage(StrEnum):
    _1 = "1"
    _2 = "2"
    _3 = "3"
    _4 = "4"

class ShowDepthGridLines(StrEnum):
    GRID_X_NONE = "GRID_X_NONE"
    GRID_X_MAJOR = "GRID_X_MAJOR"
    GRID_X_MAJOR_AND_MINOR = "GRID_X_MAJOR_AND_MINOR"

class SnapshotContentType(StrEnum):
    ALL = "ALL"
    VIEWS = "VIEWS"
    PLOTS = "PLOTS"

class SnapshotFileFormat(StrEnum):
    PNG = "PNG"
    PDF = "PDF"

class State(StrEnum):
    OPEN = "OPEN"
    SHUT = "SHUT"

class SubTitleFontSize(StrEnum):
    XX_Small = "XX_Small"
    X_Small = "X_Small"
    Small = "Small"
    Medium = "Medium"
    Large = "Large"
    X_Large = "X_Large"
    XX_Large = "XX_Large"

class SubsOrientationMode(StrEnum):
    FIXED = "FIXED"
    RANDOM = "RANDOM"

class SurfaceMode(StrEnum):
    SURFACE = "SURFACE"
    FAULTS = "FAULTS"
    NO_SURFACE = "NO_SURFACE"

class TransScalingWbhpSource(StrEnum):
    WBHP_SUMMARY = "WBHP_SUMMARY"
    WBHP_USER_DEFINED = "WBHP_USER_DEFINED"

class ValveType(StrEnum):
    ICV = "ICV"
    ICD = "ICD"
    AICD = "AICD"

class ValveUnits(StrEnum):
    UNITS_METRIC = "UNITS_METRIC"
    UNITS_FIELD = "UNITS_FIELD"
    UNITS_UNKNOWN = "UNITS_UNKNOWN"

class ViewFrom(StrEnum):
    NORTH = "NORTH"
    SOUTH = "SOUTH"
    EAST = "EAST"
    WEST = "WEST"
    TOP = "TOP"
    BOTTOM = "BOTTOM"

class VisibleCellsExportKeyword(StrEnum):
    FLUXNUM = "FLUXNUM"
    MULTNUM = "MULTNUM"
    ACTNUM = "ACTNUM"

class VolumeResultType(StrEnum):
    MOBILE = "MOBILE"
    TOTAL = "TOTAL"

class VolumeType(StrEnum):
    OIL = "OIL"
    GAS = "GAS"
    HYDROCARBON = "HYDROCARBON"

class VolumesType(StrEnum):
    RESERVOIR_VOLUMES = "RESERVOIR_VOLUMES"
    SURFACE_VOLUMES_SFIP = "SURFACE_VOLUMES_SFIP"
    SURFACE_VOLUMES_FIP = "SURFACE_VOLUMES_FIP"
    RESERVOIR_VOLUMES_COMPUTED = "RESERVOIR_VOLUMES_COMPUTED"

class WellState(StrEnum):
    OPEN = "OPEN"
    SHUT = "SHUT"
    STOP = "STOP"

class WellStatus(StrEnum):
    OPEN = "OPEN"
    SHUT = "SHUT"
    STOP = "STOP"

class WellType(StrEnum):
    OIL_PRODUCER = "OIL_PRODUCER"
    GAS_PRODUCER = "GAS_PRODUCER"
    WATER_PRODUCER = "WATER_PRODUCER"
    WATER_INJECTOR = "WATER_INJECTOR"
    GAS_INJECTOR = "GAS_INJECTOR"

class WellTypeForExport(StrEnum):
    OIL = "OIL"
    GAS = "GAS"
    WATER = "WATER"
    LIQUID = "LIQUID"

class CellFilterCollection(PdmObjectBase):
    """
    Attributes:
        active (bool): Active
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.active: bool = True
        PdmObjectBase.__init__(self, pb2_object, channel)
        if CellFilterCollection.__custom_init__ is not None:
            CellFilterCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class NamedObject(PdmObjectBase):
    """
    Attributes:
        name (str): Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.name: str = "New filter"
        PdmObjectBase.__init__(self, pb2_object, channel)
        if NamedObject.__custom_init__ is not None:
            NamedObject.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class CheckableNamedObject(NamedObject):
    """
    Attributes:
        is_checked (bool): Active
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.is_checked: bool = True
        NamedObject.__init__(self, pb2_object, channel)
        if CheckableNamedObject.__custom_init__ is not None:
            CheckableNamedObject.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class CellFilter(CheckableNamedObject):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        CheckableNamedObject.__init__(self, pb2_object, channel)
        if CellFilter.__custom_init__ is not None:
            CellFilter.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class PropertyFilter(CellFilter):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        CellFilter.__init__(self, pb2_object, channel)
        if PropertyFilter.__custom_init__ is not None:
            PropertyFilter.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class CellPropertyFilter(PropertyFilter):
    """
    Attributes:
        lower_bound (float): Min
        upper_bound (float): Max
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.lower_bound: float = 0.000000000000000e+00
        self.upper_bound: float = 0.000000000000000e+00
        PropertyFilter.__init__(self, pb2_object, channel)
        if CellPropertyFilter.__custom_init__ is not None:
            CellPropertyFilter.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class CellRangeFilter(CellFilter):
    """
    Attributes:
        cell_count_i (int):   Width
        cell_count_j (int):   Width
        cell_count_k (int):   Width
        start_index_i (int): I Start
        start_index_j (int): J Start
        start_index_k (int): K Start
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.cell_count_i: int = 1
        self.cell_count_j: int = 1
        self.cell_count_k: int = 1
        self.start_index_i: int = 1
        self.start_index_j: int = 1
        self.start_index_k: int = 1
        CellFilter.__init__(self, pb2_object, channel)
        if CellRangeFilter.__custom_init__ is not None:
            CellRangeFilter.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class ColorLegend(PdmObjectBase):
    """
    Attributes:
        color_legend_name (str): Color Legend Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.color_legend_name: str = ""
        PdmObjectBase.__init__(self, pb2_object, channel)
        if ColorLegend.__custom_init__ is not None:
            ColorLegend.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_color_legend_item(self, category_value: int=0, category_name: str="", color: str="#ffa500") -> ColorLegendItem:
        """
        Append a category item with a name and RGB color

        Arguments:
            category_value (int): 
            category_name (str): 
            color (str): 
        Returns:
            ColorLegendItem
        """
        return self._call_pdm_method_return_value("AddColorLegendItem", ColorLegendItem, category_value=category_value, category_name=category_name, color=color)


    def color_legend_items(self) -> List[ColorLegendItem]:
        """

        Returns:
             List[ColorLegendItem]
        """
        return self.children("ColorLegendItems", ColorLegendItem)


class ColorLegendCollection(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if ColorLegendCollection.__custom_init__ is not None:
            ColorLegendCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def create_color_legend(self, name: str="") -> ColorLegend:
        """
        Create a new custom color legend

        Arguments:
            name (str): 
        Returns:
            ColorLegend
        """
        return self._call_pdm_method_return_value("CreateColorLegend", ColorLegend, name=name)


    def custom_color_legends(self) -> List[ColorLegend]:
        """Custom Color Legends

        Returns:
             List[ColorLegend]
        """
        return self.children("CustomColorLegends", ColorLegend)


    def delete_color_legend(self, case: Optional[Case]=None, result_name: str="") -> None:
        """
        Remove the color legend bound to a (case, resultName) pair

        Arguments:
            case (Optional[Case]): 
            result_name (str): 
        Returns:
            
        """
        self._call_pdm_method_void("DeleteColorLegend", case=case, result_name=result_name)


    def find_default_legend_for_result(self, case: Optional[Case]=None, result_name: str="") -> Optional[ColorLegend]:
        """
        Look up the color legend bound to a (case, resultName) pair

        Arguments:
            case (Optional[Case]): 
            result_name (str): 
        Returns:
            ColorLegend
        """
        return self._call_pdm_method_return_optional_value("FindDefaultLegendForResult", ColorLegend, case=case, result_name=result_name)


    def set_default_color_legend_for_result(self, case: Optional[Case]=None, result_name: str="", color_legend: Optional[ColorLegend]=None) -> None:
        """
        Bind a color legend to a (case, resultName) pair

        Arguments:
            case (Optional[Case]): 
            result_name (str): 
            color_legend (Optional[ColorLegend]): 
        Returns:
            
        """
        self._call_pdm_method_void("SetDefaultColorLegendForResult", case=case, result_name=result_name, color_legend=color_legend)


    def update_color_legend(self, case: Optional[Case]=None, result_name: str="", legend_name: str="", category_values: List[int]=[], category_names: List[str]=[], colors: List[str]=[]) -> ColorLegend:
        """
        Update the color legend bound to a (case, resultName) pair in place, creating it if needed

        Arguments:
            case (Optional[Case]): 
            result_name (str): 
            legend_name (str): 
            category_values (List[int]): 
            category_names (List[str]): 
            colors (List[str]): 
        Returns:
            ColorLegend
        """
        return self._call_pdm_method_return_value("UpdateColorLegend", ColorLegend, case=case, result_name=result_name, legend_name=legend_name, category_values=category_values, category_names=category_names, colors=colors)


class ColorLegendItem(PdmObjectBase):
    """
    Attributes:
        category_name (str): Category Name
        category_value (int): Category Number
        color (str): Color
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.category_name: str = ""
        self.category_value: int = 0
        self.color: str = "#000000"
        PdmObjectBase.__init__(self, pb2_object, channel)
        if ColorLegendItem.__custom_init__ is not None:
            ColorLegendItem.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class CombinedFilter(CellFilter):
    """
    Attributes:
        combine_mode (CombineMode): One of [AND, OR]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.combine_mode: CombineMode = CombineMode.AND
        CellFilter.__init__(self, pb2_object, channel)
        if CombinedFilter.__custom_init__ is not None:
            CombinedFilter.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_combined_filter(self, name: str="", combine_mode: CombineMode=CombineMode.AND, filter_mode: FilterMode=FilterMode.INCLUDE) -> CombinedFilter:
        """
        Add a nested combined filter as a child of this combined filter

        Arguments:
            name (str): 
            combine_mode (CombineMode): One of [AND, OR]
            filter_mode (FilterMode): One of [INCLUDE, EXCLUDE]
        Returns:
            CombinedFilter
        """
        return self._call_pdm_method_return_value("AddCombinedFilter", CombinedFilter, name=name, combine_mode=combine_mode, filter_mode=filter_mode)


    def add_formation_filter(self, formation_names: List[str]=[], filter_mode: str="INCLUDE") -> FormationFilter:
        """
        Add a new formation filter as a child of this combined filter. Formation names are resolved against the filter case, which is the main case for an ensemble

        Arguments:
            formation_names (List[str]): Formations to select. Empty selects all
            filter_mode (str): INCLUDE or EXCLUDE
        Returns:
            FormationFilter
        """
        return self._call_pdm_method_return_value("AddFormationFilter", FormationFilter, formation_names=formation_names, filter_mode=filter_mode)


    def add_property_filter(self, result_variable: str="", result_type: str="") -> CellPropertyFilter:
        """
        Add a new property filter as a child of this combined filter

        Arguments:
            result_variable (str): 
            result_type (str): 
        Returns:
            CellPropertyFilter
        """
        return self._call_pdm_method_return_value("AddPropertyFilter", CellPropertyFilter, result_variable=result_variable, result_type=result_type)


    def add_range_filter(self, name: str="", start_i: int=-1, start_j: int=-1, start_k: int=-1, cell_count_i: int=-1, cell_count_j: int=-1, cell_count_k: int=-1) -> CellRangeFilter:
        """
        Add a new IJK range filter as a child of this combined filter

        Arguments:
            name (str): 
            start_i (int): 
            start_j (int): 
            start_k (int): 
            cell_count_i (int): 
            cell_count_j (int): 
            cell_count_k (int): 
        Returns:
            CellRangeFilter
        """
        return self._call_pdm_method_return_value("AddRangeFilter", CellRangeFilter, name=name, start_i=start_i, start_j=start_j, start_k=start_k, cell_count_i=cell_count_i, cell_count_j=cell_count_j, cell_count_k=cell_count_k)


    def filters(self) -> List[CellFilter]:
        """Filters

        Returns:
             List[CellFilter]
        """
        return self.children("Filters", CellFilter)


class CompletionTemplateCollection(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if CompletionTemplateCollection.__custom_init__ is not None:
            CompletionTemplateCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def valve_templates(self) -> Optional[ValveTemplateCollection]:
        """

        Returns:
             ValveTemplateCollection
        """
        children = self.children("ValveTemplates", ValveTemplateCollection)
        return children[0] if len(children) > 0 else None


class Case(PdmObjectBase):
    """
    The ResInsight base class for Cases

    Attributes:
        file_path (Optional[str]): Case File Name
        id (int): Case ID
        name (str): Case Name
        name_setting (NameSetting): One of [FULL_CASE_NAME, SHORT_CASE_NAME, CUSTOM_NAME]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.file_path: Optional[str] = None
        self.id: int = -1
        self.name: str = ""
        self.name_setting: NameSetting = NameSetting.FULL_CASE_NAME
        PdmObjectBase.__init__(self, pb2_object, channel)
        if Case.__custom_init__ is not None:
            Case.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def create_view(self, ) -> View:
        """
        Create a new 3D view in the case

        Arguments:
            
        Returns:
            View
        """
        return self._call_pdm_method_return_value("createView", View)


    def replace_grid(self, new_grid_file: str="", project_file: str="") -> None:
        """
        Replace the grid file of the case and reload the project

        Arguments:
            new_grid_file (str): Path to the new grid file (EGRID, GRID, GRDECL or ODB)
            project_file (str): Optional project file to reload. Defaults to the current project file.
        Returns:
            
        """
        self._call_pdm_method_void("replaceGrid", new_grid_file=new_grid_file, project_file=project_file)


    def set_formation_names(self, formation_names: Optional[FormationNames]=None) -> None:
        """
        Set the active formation names of the case

        Arguments:
            formation_names (Optional[FormationNames]): Formation names object, e.g. from Project.import_formation_names()
        Returns:
            
        """
        self._call_pdm_method_void("setFormationNames", formation_names=formation_names)


class Reservoir(Case):
    """
    Abstract base class for Eclipse Cases

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        Case.__init__(self, pb2_object, channel)
        if Reservoir.__custom_init__ is not None:
            Reservoir.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_result_alias(self, result_name: str="", alias_name: str="") -> None:
        """
        Add Result Alias

        Arguments:
            result_name (str): 
            alias_name (str): 
        Returns:
            
        """
        self._call_pdm_method_void("add_result_alias", result_name=result_name, alias_name=alias_name)


    def add_well_target_mapping(self, name: str="") -> WellTargetMapping:
        """
        Create a well target mapping with the same defaults as the user interface. Set fields on the returned object, call update() and then compute().

        Arguments:
            name (str): Name of the well target mapping. Automatically generated if empty
        Returns:
            WellTargetMapping
        """
        return self._call_pdm_method_return_value("AddWellTargetMapping", WellTargetMapping, name=name)


    def clear_result_aliases(self, ) -> None:
        """
        Clear Result Aliases

        Arguments:
            
        Returns:
            
        """
        self._call_pdm_method_void("clear_result_aliases")


    def create_lgr_for_completions(self, well_paths: List[WellPath]=[], time_step: int=0, refinement_i: int=1, refinement_j: int=1, refinement_k: int=1, split_type: LgrSplitType=LgrSplitType.LGR_PER_COMPLETION) -> None:
        """
        Create temporary local grid refinements around the completions of the given well paths

        Arguments:
            well_paths (List[WellPath]): Well paths to create LGRs for
            time_step (int): Zero-based time step index
            refinement_i (int): Number of refined cells in I direction
            refinement_j (int): Number of refined cells in J direction
            refinement_k (int): Number of refined cells in K direction
            split_type (LgrSplitType): One of [LGR_PER_CELL, LGR_PER_COMPLETION, LGR_PER_WELL]
        Returns:
            
        """
        self._call_pdm_method_void("createLgrForCompletions", well_paths=well_paths, time_step=time_step, refinement_i=refinement_i, refinement_j=refinement_j, refinement_k=refinement_k, split_type=split_type)


    def create_multiple_fractures(self, well_paths: List[WellPath]=[], fracture_template: Optional[FractureTemplate]=None, min_dist_from_well_td: float=1.000000000000000e+02, max_fractures_per_well: int=100, top_layer: int=-1, base_layer: int=-1, spacing: float=3.000000000000000e+02, action: MultipleFracturesAction=MultipleFracturesAction.APPEND_FRACTURES) -> None:
        """
        Create multiple fractures along the given well paths using a fracture template

        Arguments:
            well_paths (List[WellPath]): Well paths to create fractures for
            fracture_template (Optional[FractureTemplate]): Template used for the created fractures
            min_dist_from_well_td (float): Minimum distance from the well total depth
            max_fractures_per_well (int): 
            top_layer (int): Zero-based K index of the top layer. -1 uses the top of the grid.
            base_layer (int): Zero-based K index of the base layer. -1 uses the bottom of the grid.
            spacing (float): Distance between fractures
            action (MultipleFracturesAction): One of [APPEND_FRACTURES, REPLACE_FRACTURES]
        Returns:
            
        """
        self._call_pdm_method_void("createMultipleFractures", well_paths=well_paths, fracture_template=fracture_template, min_dist_from_well_td=min_dist_from_well_td, max_fractures_per_well=max_fractures_per_well, top_layer=top_layer, base_layer=base_layer, spacing=spacing, action=action)


    def data_analytics_collection(self) -> Optional[DataAnalyticsCollection]:
        """Data Analytics

        Returns:
             DataAnalyticsCollection
        """
        children = self.children("DataAnalyticsCollection", DataAnalyticsCollection)
        return children[0] if len(children) > 0 else None


    def data_filter_collection(self) -> Optional[DataFilterCollection]:
        """Data Filters

        Returns:
             DataFilterCollection
        """
        children = self.children("DataFilterCollection", DataFilterCollection)
        return children[0] if len(children) > 0 else None


    def export_completions(self, well_paths: List[WellPath]=[], time_step: int=0, export_folder: str="", custom_file_name: str="", file_split: CompletionExportSplit=CompletionExportSplit.SPLIT_ON_WELL, compdat_export: CompdatExportType=CompdatExportType.TRANSMISSIBILITIES, include_msw: bool=True, use_ntg_horizontally: bool=False, include_perforations: bool=True, include_fishbones: bool=True, include_fractures: bool=True, exclude_main_bore_for_fishbones: bool=False, perform_trans_scaling: bool=False, trans_scaling_time_step: int=0, trans_scaling_wbhp_source: TransScalingWbhpSource=TransScalingWbhpSource.WBHP_SUMMARY, trans_scaling_wbhp: float=2.000000000000000e+02, export_comments: bool=True, export_welspec: bool=True) -> None:
        """
        Export completion data (COMPDAT, WELSPECS, MSW keywords etc.) for well paths in this case

        Arguments:
            well_paths (List[WellPath]): Well paths to export. Empty list exports all visible well paths.
            time_step (int): Zero-based time step index
            export_folder (str): Folder to write the export files to
            custom_file_name (str): Optional file name (without folder) used when FileSplit is UNIFIED_FILE
            file_split (CompletionExportSplit): One of [UNIFIED_FILE, SPLIT_ON_WELL]
            compdat_export (CompdatExportType): One of [TRANSMISSIBILITIES, WPIMULT_AND_DEFAULT_CONNECTION_FACTORS]
            include_msw (bool): Export Multi Segment Well model
            use_ntg_horizontally (bool): 
            include_perforations (bool): 
            include_fishbones (bool): 
            include_fractures (bool): 
            exclude_main_bore_for_fishbones (bool): 
            perform_trans_scaling (bool): 
            trans_scaling_time_step (int): 
            trans_scaling_wbhp_source (TransScalingWbhpSource): One of [WBHP_SUMMARY, WBHP_USER_DEFINED]
            trans_scaling_wbhp (float): 
            export_comments (bool): Export data source as comments
            export_welspec (bool): Export WELSPEC keyword
        Returns:
            
        """
        self._call_pdm_method_void("exportCompletions", well_paths=well_paths, time_step=time_step, export_folder=export_folder, custom_file_name=custom_file_name, file_split=file_split, compdat_export=compdat_export, include_msw=include_msw, use_ntg_horizontally=use_ntg_horizontally, include_perforations=include_perforations, include_fishbones=include_fishbones, include_fractures=include_fractures, exclude_main_bore_for_fishbones=exclude_main_bore_for_fishbones, perform_trans_scaling=perform_trans_scaling, trans_scaling_time_step=trans_scaling_time_step, trans_scaling_wbhp_source=trans_scaling_wbhp_source, trans_scaling_wbhp=trans_scaling_wbhp, export_comments=export_comments, export_welspec=export_welspec)


    def export_corner_point_grid_internal(self, zcorn_key: str="", coord_key: str="", actnum_key: str="") -> None:
        """
        Export Corner Point Grid Internal

        Arguments:
            zcorn_key (str): 
            coord_key (str): 
            actnum_key (str): 
        Returns:
            
        """
        self._call_pdm_method_void("export_corner_point_grid_internal", zcorn_key=zcorn_key, coord_key=coord_key, actnum_key=actnum_key)


    def export_lgr_for_completions(self, well_paths: List[WellPath]=[], time_step: int=0, export_folder: str="", refinement_i: int=1, refinement_j: int=1, refinement_k: int=1, split_type: LgrSplitType=LgrSplitType.LGR_PER_COMPLETION) -> None:
        """
        Export local grid refinements around the completions of the given well paths to CARFIN files

        Arguments:
            well_paths (List[WellPath]): Well paths to export LGRs for
            time_step (int): Zero-based time step index
            export_folder (str): Folder to write the export files to
            refinement_i (int): Number of refined cells in I direction
            refinement_j (int): Number of refined cells in J direction
            refinement_k (int): Number of refined cells in K direction
            split_type (LgrSplitType): One of [LGR_PER_CELL, LGR_PER_COMPLETION, LGR_PER_WELL]
        Returns:
            
        """
        self._call_pdm_method_void("exportLgrForCompletions", well_paths=well_paths, time_step=time_step, export_folder=export_folder, refinement_i=refinement_i, refinement_j=refinement_j, refinement_k=refinement_k, split_type=split_type)


    def export_msw_completions(self, well_paths: List[WellPath]=[], export_folder: str="", file_split: CompletionExportSplit=CompletionExportSplit.SPLIT_ON_WELL, include_perforations: bool=True, include_fishbones: bool=True, include_fractures: bool=True) -> None:
        """
        Export the Multi Segment Well model keywords for well paths in this case

        Arguments:
            well_paths (List[WellPath]): Well paths to export
            export_folder (str): Folder to write the export files to
            file_split (CompletionExportSplit): One of [UNIFIED_FILE, SPLIT_ON_WELL]
            include_perforations (bool): 
            include_fishbones (bool): 
            include_fractures (bool): 
        Returns:
            
        """
        self._call_pdm_method_void("exportMswCompletions", well_paths=well_paths, export_folder=export_folder, file_split=file_split, include_perforations=include_perforations, include_fishbones=include_fishbones, include_fractures=include_fractures)


    def export_property(self, time_step: int=-1, property_name: str="", eclipse_keyword: str="", undefined_value: float=0.000000000000000e+00, export_file: str="") -> None:
        """
        Export a cell property of the case to a GRDECL style text file

        Arguments:
            time_step (int): Zero-based time step index. Ignored for static properties.
            property_name (str): Name of the property to export
            eclipse_keyword (str): Keyword written to the file header. Defaults to the property name.
            undefined_value (float): Value written for undefined cells
            export_file (str): Full path of the file to write
        Returns:
            
        """
        self._call_pdm_method_void("exportProperty", time_step=time_step, property_name=property_name, eclipse_keyword=eclipse_keyword, undefined_value=undefined_value, export_file=export_file)


    def export_values_internal(self, coordinate_x: str="", coordinate_y: str="", coordinate_z: str="", result_key: str="", property_type: str="", property_name: str="", time_step: int=0, porosity_model: str="") -> None:
        """
        Export Values Internal

        Arguments:
            coordinate_x (str): 
            coordinate_y (str): 
            coordinate_z (str): 
            result_key (str): 
            property_type (str): 
            property_name (str): 
            time_step (int): 
            porosity_model (str): 
        Returns:
            
        """
        self._call_pdm_method_void("export_values_internal", coordinate_x=coordinate_x, coordinate_y=coordinate_y, coordinate_z=coordinate_z, result_key=result_key, property_type=property_type, property_name=property_name, time_step=time_step, porosity_model=porosity_model)


    def filtered_cells_internal(self, filter: Optional[CellFilter]=None, mask_key: str="", time_step: int=0, grid_index: int=0) -> None:
        """
        Apply a cell filter to this case for a grid + time step and write a per-cell 0/1 mask to the key-value store. The vector length and ordering match grid_property(...) for the same grid index.

        Arguments:
            filter (Optional[CellFilter]): Cell Filter
            mask_key (str): 
            time_step (int): 
            grid_index (int): 
        Returns:
            
        """
        self._call_pdm_method_void("filtered_cells_internal", filter=filter, mask_key=mask_key, time_step=time_step, grid_index=grid_index)


    def import_properties(self, file_names: List[str]=[]) -> DataContainerString:
        """
        Import Properties

        Arguments:
            file_names (List[str]): 
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("import_properties", DataContainerString, file_names=file_names)


    def property_data_type(self, property_type: PropertyType=PropertyType.DYNAMIC_NATIVE, property_name: str="", porosity_model: PorosityModelType=PorosityModelType.MATRIX_MODEL) -> PropertyDataType:
        """
        Get the data type (FLOAT or INTEGER) of a grid property

        Arguments:
            property_type (PropertyType): One of [DYNAMIC_NATIVE, STATIC_NATIVE, SOURSIMRL, GENERATED, INPUT_PROPERTY, FORMATION_NAMES, ALLAN_DIAGRAMS, FLOW_DIAGNOSTICS, INJECTION_FLOODING, QUALITY_CONTROL]
            property_name (str): 
            porosity_model (PorosityModelType): One of [MATRIX_MODEL, FRACTURE_MODEL]
        Returns:
            PropertyDataType
        """
        _container = self._call_pdm_method_return_value("property_data_type", DataContainerEnum, property_type=property_type, property_name=property_name, porosity_model=porosity_model)
        return PropertyDataType(_container.value)


class CornerPointCase(Reservoir):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        Reservoir.__init__(self, pb2_object, channel)
        if CornerPointCase.__custom_init__ is not None:
            CornerPointCase.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def replace_corner_point_grid_internal(self, nx: int=0, ny: int=0, nz: int=0, coord_key: str="", zcorn_key: str="", actnum_key: str="") -> None:
        """
        Replace Corner Point Grid

        Arguments:
            nx (int): 
            ny (int): 
            nz (int): 
            coord_key (str): 
            zcorn_key (str): 
            actnum_key (str): 
        Returns:
            
        """
        self._call_pdm_method_void("replace_corner_point_grid_internal", nx=nx, ny=ny, nz=nz, coord_key=coord_key, zcorn_key=zcorn_key, actnum_key=actnum_key)


class CurveIntersection(PdmObjectBase):
    """
    Attributes:
        name (str): Name
        points (List[List[float]]): Points
        simulation_well (Optional[SimulationWell]): Simulation Well
        type (CrossSectionType): One of [CS_WELL_PATH, CS_SIMULATION_WELL, CS_POLYLINE, CS_AZIMUTHLINE, CS_POLYGON]
        well_path (Optional[WellPath]): Well Path        
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.name: str = "Intersection Name"
        self.points: List[List[float]] = []
        self.simulation_well: Optional[SimulationWell] = None
        self.type: CrossSectionType = CrossSectionType.CS_POLYLINE
        self.well_path: Optional[WellPath] = None
        PdmObjectBase.__init__(self, pb2_object, channel)
        if CurveIntersection.__custom_init__ is not None:
            CurveIntersection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def geometry(self, geometry_type: GeometryType=GeometryType.FULL_3D) -> TriangleGeometry:
        """
        

        Arguments:
            geometry_type (GeometryType): One of [FULL_3D, PROJECTED_TO_PLANE]
        Returns:
            TriangleGeometry
        """
        return self._call_pdm_method_return_value("geometry", TriangleGeometry, geometry_type=geometry_type)


    def geometry_result(self, geometry_type: GeometryType=GeometryType.FULL_3D) -> DataContainerFloat:
        """
        

        Arguments:
            geometry_type (GeometryType): One of [FULL_3D, PROJECTED_TO_PLANE]
        Returns:
            DataContainerFloat
        """
        return self._call_pdm_method_return_value("geometryResult", DataContainerFloat, geometry_type=geometry_type)


class CustomSegmentInterval(PdmObjectBase):
    """
    CustomSegmentInterval

    Attributes:
        end_md (float): End MD
        start_md (float): Start MD
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.end_md: float = 1.000000000000000e+02
        self.start_md: float = 0.000000000000000e+00
        PdmObjectBase.__init__(self, pb2_object, channel)
        if CustomSegmentInterval.__custom_init__ is not None:
            CustomSegmentInterval.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class DataAnalyticsCollection(PdmObjectBase):
    """
    Data analytics objects of a case

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if DataAnalyticsCollection.__custom_init__ is not None:
            DataAnalyticsCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def well_target_mappings(self) -> List[WellTargetMapping]:
        """Well Target Mappings

        Returns:
             List[WellTargetMapping]
        """
        return self.children("WellTargetMappings", WellTargetMapping)


class DataContainerEnum(PdmObjectBase):
    """
    Attributes:
        value (str): Value
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.value: str = ""
        PdmObjectBase.__init__(self, pb2_object, channel)
        if DataContainerEnum.__custom_init__ is not None:
            DataContainerEnum.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class DataContainerFloat(PdmObjectBase):
    """
    Attributes:
        values (List[float]): Float Values
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.values: List[float] = []
        PdmObjectBase.__init__(self, pb2_object, channel)
        if DataContainerFloat.__custom_init__ is not None:
            DataContainerFloat.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class DataContainerString(PdmObjectBase):
    """
    Attributes:
        values (List[str]): String Values
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.values: List[str] = []
        PdmObjectBase.__init__(self, pb2_object, channel)
        if DataContainerString.__custom_init__ is not None:
            DataContainerString.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class DataContainerTime(PdmObjectBase):
    """
    Attributes:
        values (List[int]): Time Values
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.values: List[int] = []
        PdmObjectBase.__init__(self, pb2_object, channel)
        if DataContainerTime.__custom_init__ is not None:
            DataContainerTime.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class DataFilterCollection(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if DataFilterCollection.__custom_init__ is not None:
            DataFilterCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_combined_filter(self, name: str="", combine_mode: CombineMode=CombineMode.AND, filter_mode: FilterMode=FilterMode.INCLUDE) -> CombinedFilter:
        """
        Add a new combined filter to the data filter collection

        Arguments:
            name (str): 
            combine_mode (CombineMode): One of [AND, OR]
            filter_mode (FilterMode): One of [INCLUDE, EXCLUDE]
        Returns:
            CombinedFilter
        """
        return self._call_pdm_method_return_value("AddCombinedFilter", CombinedFilter, name=name, combine_mode=combine_mode, filter_mode=filter_mode)


    def add_formation_filter(self, formation_names: List[str]=[], filter_mode: str="INCLUDE") -> FormationFilter:
        """
        Add a new formation filter to the data filter collection. Formation names are resolved against the filter case, which is the main case for an ensemble

        Arguments:
            formation_names (List[str]): Formations to select. Empty selects all
            filter_mode (str): INCLUDE or EXCLUDE
        Returns:
            FormationFilter
        """
        return self._call_pdm_method_return_value("AddFormationFilter", FormationFilter, formation_names=formation_names, filter_mode=filter_mode)


    def filters(self) -> List[CellFilter]:
        """Filters

        Returns:
             List[CellFilter]
        """
        return self.children("Filters", CellFilter)


class SurfaceInterface(PdmObjectBase):
    """
    Attributes:
        depth_offset (float): Depth Offset
        surface_user_description (str): Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.depth_offset: float = 0.000000000000000e+00
        self.surface_user_description: str = ""
        PdmObjectBase.__init__(self, pb2_object, channel)
        if SurfaceInterface.__custom_init__ is not None:
            SurfaceInterface.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def export_to_file(self, file_name: str="") -> None:
        """
        Export a surface to file

        Arguments:
            file_name (str): Filename to export surface to
        Returns:
            
        """
        self._call_pdm_method_void("ExportToFile", file_name=file_name)


class DepthSurface(SurfaceInterface):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        SurfaceInterface.__init__(self, pb2_object, channel)
        if DepthSurface.__custom_init__ is not None:
            DepthSurface.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class DiameterRoughnessInterval(PdmObjectBase):
    """
    DiameterRoughnessInterval

    Attributes:
        diameter (float): Diameter
        end_md (float): End MD
        roughness_factor (float): Roughness Factor
        start_md (float): Start MD
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.diameter: float = 1.520000000000000e-01
        self.end_md: float = 0.000000000000000e+00
        self.roughness_factor: float = 1.000000000000000e-05
        self.start_md: float = 0.000000000000000e+00
        PdmObjectBase.__init__(self, pb2_object, channel)
        if DiameterRoughnessInterval.__custom_init__ is not None:
            DiameterRoughnessInterval.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class EclipseCase(Reservoir):
    """
    The Regular Eclipse Results Case

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        Reservoir.__init__(self, pb2_object, channel)
        if EclipseCase.__custom_init__ is not None:
            EclipseCase.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def create_saturation_pressure_plots(self, time_step: int=0) -> None:
        """
        Create saturation pressure plots (PRESSURE vs PBUB/PDEW per EQUIL region) for the case

        Arguments:
            time_step (int): Zero-based time step index
        Returns:
            
        """
        self._call_pdm_method_void("createSaturationPressurePlots", time_step=time_step)


    def export_flow_characteristics(self, time_steps: List[int]=[], injectors: List[str]=[], producers: List[str]=[], file_name: str="", minimum_communication: float=0.000000000000000e+00, aquifer_cell_threshold: float=1.000000000000000e-01) -> None:
        """
        Export flow characteristics computed by flow diagnostics to a text file

        Arguments:
            time_steps (List[int]): Zero-based time step indices
            injectors (List[str]): Injector well names
            producers (List[str]): Producer well names
            file_name (str): File to write. Relative paths are resolved against the project folder.
            minimum_communication (float): 
            aquifer_cell_threshold (float): 
        Returns:
            
        """
        self._call_pdm_method_void("exportFlowCharacteristics", time_steps=time_steps, injectors=injectors, producers=producers, file_name=file_name, minimum_communication=minimum_communication, aquifer_cell_threshold=aquifer_cell_threshold)


class ElasticProperties(PdmObjectBase):
    """
    Attributes:
        file_path (Optional[str]): File Path
        properties_table (str): Properties Table
        show_scaled_properties (bool): Show Scaled Properties
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.file_path: Optional[str] = None
        self.properties_table: str = ""
        self.show_scaled_properties: bool = True
        PdmObjectBase.__init__(self, pb2_object, channel)
        if ElasticProperties.__custom_init__ is not None:
            ElasticProperties.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_property_scaling(self, formation: str="", facies: str="", property: str="", scale: float=1.000000000000000e+00) -> ElasticPropertyScaling:
        """
        Add Elastic Property Scaling

        Arguments:
            formation (str): Formation
            facies (str): Facies
            property (str): Property
            scale (float): Scale
        Returns:
            ElasticPropertyScaling
        """
        return self._call_pdm_method_return_value("AddPropertyScaling", ElasticPropertyScaling, formation=formation, facies=facies, property=property, scale=scale)


    def property_scaling_collection(self) -> Optional[ElasticPropertyScalingCollection]:
        """PropertyScalingCollection

        Returns:
             ElasticPropertyScalingCollection
        """
        children = self.children("PropertyScalingCollection", ElasticPropertyScalingCollection)
        return children[0] if len(children) > 0 else None


class ElasticPropertyScaling(CheckableNamedObject):
    """
    Attributes:
        facies (str): Facies
        formation (str): Formation
        property (Property): One of [UNDEFINED, FACIES, LAYERS, POROSITY, PERMEABILITY_X, PERMEABILITY_Z, INITIAL_PRESSURE, PRESSURE, STRESS, INITIAL_STRESS, STRESS_GRADIENT, YOUNGS_MODULUS, POISSONS_RATIO, K_IC, PROPPANT_EMBEDMENT, BIOT_COEFFICIENT, K0, FLUID_LOSS_COEFFICIENT, SPURT_LOSS, TEMPERATURE, RELATIVE_PERMEABILITY_FACTOR, PORO_ELASTIC_CONSTANT, THERMAL_EXPANSION_COEFFICIENT, IMMOBILE_FLUID_SATURATION, NET_TO_GROSS, POROSITY_UNSCALED, EQLNUM, PRESSURE_GRADIENT, FORMATIONS]
        scale (float): Scale
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.facies: str = ""
        self.formation: str = ""
        self.property: Property = Property.YOUNGS_MODULUS
        self.scale: float = 1.000000000000000e+00
        CheckableNamedObject.__init__(self, pb2_object, channel)
        if ElasticPropertyScaling.__custom_init__ is not None:
            ElasticPropertyScaling.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class ElasticPropertyScalingCollection(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if ElasticPropertyScalingCollection.__custom_init__ is not None:
            ElasticPropertyScalingCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def elastic_property_scalings(self) -> List[ElasticPropertyScaling]:
        """Elastic Property Scalings

        Returns:
             List[ElasticPropertyScaling]
        """
        return self.children("ElasticPropertyScalings", ElasticPropertyScaling)


class EmCase(Reservoir):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        Reservoir.__init__(self, pb2_object, channel)
        if EmCase.__custom_init__ is not None:
            EmCase.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class EnsembleStatisticsSurface(SurfaceInterface):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        SurfaceInterface.__init__(self, pb2_object, channel)
        if EnsembleStatisticsSurface.__custom_init__ is not None:
            EnsembleStatisticsSurface.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class PdmNestedCollectionBase(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if PdmNestedCollectionBase.__custom_init__ is not None:
            PdmNestedCollectionBase.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_folder(self, folder_name: str="Folder", on_name_conflict: NameConflictPolicy=NameConflictPolicy.FAIL) -> PdmNestedCollectionBase:
        """
        Add a new folder. Raises an error on a folder that cannot hold folders: an imported polygon file, or a cloud polygon source, folder or address

        Arguments:
            folder_name (str): New folder name
            on_name_conflict (NameConflictPolicy): One of [FAIL, AUTO_RENAME, OVERWRITE]
        Returns:
            PdmNestedCollectionBase
        """
        return self._call_pdm_method_return_value("AddFolder", PdmNestedCollectionBase, folder_name=folder_name, on_name_conflict=on_name_conflict)


    def collection_name_internal(self, ) -> DataContainerString:
        """
        Name of the folder

        Arguments:
            
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("CollectionNameInternal", DataContainerString)


class SurfaceCollection(PdmNestedCollectionBase):
    """
    Attributes:
        surface_user_description (str): Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.surface_user_description: str = "Surfaces"
        PdmNestedCollectionBase.__init__(self, pb2_object, channel)
        if SurfaceCollection.__custom_init__ is not None:
            SurfaceCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_folder(self, folder_name: str="Folder", on_name_conflict: NameConflictPolicy=NameConflictPolicy.FAIL) -> SurfaceCollection:
        """
        Add a new folder. Raises an error on a folder that cannot hold folders: an imported polygon file, or a cloud polygon source, folder or address

        Arguments:
            folder_name (str): New folder name
            on_name_conflict (NameConflictPolicy): One of [FAIL, AUTO_RENAME, OVERWRITE]
        Returns:
            SurfaceCollection
        """
        return self._call_pdm_method_return_value("AddFolder", SurfaceCollection, folder_name=folder_name, on_name_conflict=on_name_conflict)


    def import_surface(self, file_name: str="", on_name_conflict: NameConflictPolicy=NameConflictPolicy.FAIL) -> Surface:
        """
        Import a new surface from file

        Arguments:
            file_name (str): Filename to import surface from
            on_name_conflict (NameConflictPolicy): One of [FAIL, AUTO_RENAME, OVERWRITE]
        Returns:
            Surface
        """
        return self._call_pdm_method_return_value("ImportSurface", Surface, file_name=file_name, on_name_conflict=on_name_conflict)


    def new_regular_surface(self, name: str="", on_name_conflict: NameConflictPolicy=NameConflictPolicy.FAIL, origin_x: float=0.000000000000000e+00, origin_y: float=0.000000000000000e+00, depth: float=0.000000000000000e+00, nx: int=10, ny: int=10, increment_x: float=2.000000000000000e+01, increment_y: float=2.000000000000000e+01, rotation: float=0.000000000000000e+00) -> RegularSurface:
        """
        Create a new regular surface

        Arguments:
            name (str): 
            on_name_conflict (NameConflictPolicy): One of [FAIL, AUTO_RENAME, OVERWRITE]
            origin_x (float): 
            origin_y (float): 
            depth (float): 
            nx (int): 
            ny (int): 
            increment_x (float): 
            increment_y (float): 
            rotation (float): 
        Returns:
            RegularSurface
        """
        return self._call_pdm_method_return_value("NewRegularSurface", RegularSurface, name=name, on_name_conflict=on_name_conflict, origin_x=origin_x, origin_y=origin_y, depth=depth, nx=nx, ny=ny, increment_x=increment_x, increment_y=increment_y, rotation=rotation)


    def new_surface(self, case: Optional[Case]=None, k_index: int=0) -> GridCaseSurface:
        """
        Create a new surface

        Arguments:
            case (Optional[Case]): 
            k_index (int): 
        Returns:
            GridCaseSurface
        """
        return self._call_pdm_method_return_value("NewSurface", GridCaseSurface, case=case, k_index=k_index)


    def new_triangulated_surface(self, name: str="", on_name_conflict: NameConflictPolicy=NameConflictPolicy.FAIL) -> TriangulatedSurface:
        """
        Create a new triangulated surface

        Arguments:
            name (str): 
            on_name_conflict (NameConflictPolicy): One of [FAIL, AUTO_RENAME, OVERWRITE]
        Returns:
            TriangulatedSurface
        """
        return self._call_pdm_method_return_value("NewTriangulatedSurface", TriangulatedSurface, name=name, on_name_conflict=on_name_conflict)


    def sub_collections(self) -> List[SurfaceCollection]:
        """Surfaces

        Returns:
             List[SurfaceCollection]
        """
        return self.children("SubCollections", SurfaceCollection)


    def surfaces_field(self) -> List[SurfaceInterface]:
        """Surfaces

        Returns:
             List[SurfaceInterface]
        """
        return self.children("SurfacesField", SurfaceInterface)


class EnsembleSurface(SurfaceCollection):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        SurfaceCollection.__init__(self, pb2_object, channel)
        if EnsembleSurface.__custom_init__ is not None:
            EnsembleSurface.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class EnsembleWellLogs(NamedObject):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        NamedObject.__init__(self, pb2_object, channel)
        if EnsembleWellLogs.__custom_init__ is not None:
            EnsembleWellLogs.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class FaciesInitialPressureConfig(PdmObjectBase):
    """
    Attributes:
        facies_name (str): Facies
        facies_value (int): Value
        fraction (float): Δ Pressure Fraction
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.facies_name: str = ""
        self.facies_value: int = -1
        self.fraction: float = 1.000000000000000e+00
        PdmObjectBase.__init__(self, pb2_object, channel)
        if FaciesInitialPressureConfig.__custom_init__ is not None:
            FaciesInitialPressureConfig.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class FaciesProperties(PdmObjectBase):
    """
    Attributes:
        color_legend (Optional[ColorLegend]): Colors
        file_path (Optional[str]): File Path
        properties_table (str): Properties Table
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.color_legend: Optional[ColorLegend] = None
        self.file_path: Optional[str] = None
        self.properties_table: str = ""
        PdmObjectBase.__init__(self, pb2_object, channel)
        if FaciesProperties.__custom_init__ is not None:
            FaciesProperties.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def facies_definition(self) -> Optional[EclipseResult]:
        """

        Returns:
             EclipseResult
        """
        children = self.children("FaciesDefinition", EclipseResult)
        return children[0] if len(children) > 0 else None


class FaultInView(PdmObjectBase):
    """
    A fault belonging to a view's fault collection

    Attributes:
        fault_name (str): Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.fault_name: str = ""
        PdmObjectBase.__init__(self, pb2_object, channel)
        if FaultInView.__custom_init__ is not None:
            FaultInView.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class FaultInViewCollection(PdmObjectBase):
    """
    Per-view fault collection

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if FaultInViewCollection.__custom_init__ is not None:
            FaultInViewCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def faults(self) -> List[FaultInView]:
        """Faults

        Returns:
             List[FaultInView]
        """
        return self.children("Faults", FaultInView)


class SummaryCase(PdmObjectBase):
    """
    The Base Class for all Summary Cases

    Attributes:
        auto_shorty_name (bool): 
        id (int): Case ID
        include_in_auto_reload (bool): Include in Automatic Case Reloads
        name_setting (NameSetting): One of [FULL_CASE_NAME, SHORT_CASE_NAME, CUSTOM_NAME]
        short_name (str): Display Name
        show_sub_nodes_in_tree (bool): Show Summary Data Sub-Tree
        summary_header_filename (Optional[str]): Summary Header File
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.auto_shorty_name: bool = False
        self.id: int = -1
        self.include_in_auto_reload: bool = False
        self.name_setting: NameSetting = NameSetting.FULL_CASE_NAME
        self.short_name: str = ""
        self.show_sub_nodes_in_tree: bool = True
        self.summary_header_filename: Optional[str] = None
        PdmObjectBase.__init__(self, pb2_object, channel)
        if SummaryCase.__custom_init__ is not None:
            SummaryCase.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def available_addresses(self, ) -> DataContainerString:
        """
        

        Arguments:
            
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("availableAddresses", DataContainerString)


    def available_time_steps(self, ) -> DataContainerTime:
        """
        

        Arguments:
            
        Returns:
            DataContainerTime
        """
        return self._call_pdm_method_return_value("availableTimeSteps", DataContainerTime)


    def resample_values(self, address: str="", resampling_period: str="") -> ResampleData:
        """
        

        Arguments:
            address (str): Formatted address specifying the summary vector
            resampling_period (str): Resampling Period
        Returns:
            ResampleData
        """
        return self._call_pdm_method_return_value("resampleValues", ResampleData, address=address, resampling_period=resampling_period)


    def set_summary_values(self, address: str="", unit: str="", values: List[float]=[]) -> None:
        """
        

        Arguments:
            address (str): Formatted address specifying the summary vector
            unit (str): Unit
            values (List[float]): Values
        Returns:
            
        """
        self._call_pdm_method_void("setSummaryValues", address=address, unit=unit, values=values)


    def summary_vector_values(self, address: str="") -> DataContainerFloat:
        """
        Get all values for a summary vector

        Arguments:
            address (str): Formatted address specifying the summary vector
        Returns:
            DataContainerFloat
        """
        return self._call_pdm_method_return_value("summaryVectorValues", DataContainerFloat, address=address)


class FileSummaryCase(SummaryCase):
    """
    A Summary Case based on SMSPEC files

    Attributes:
        include_restart_files (bool): Include Restart Files
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.include_restart_files: bool = False
        SummaryCase.__init__(self, pb2_object, channel)
        if FileSummaryCase.__custom_init__ is not None:
            FileSummaryCase.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class FishbonesCollection(CheckableNamedObject):
    """
    Attributes:
        main_bore_diameter (float): Main Bore Diameter
        main_bore_skin_factor (float): Main Bore Skin Factor
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.main_bore_diameter: float = 2.160000000000000e-01
        self.main_bore_skin_factor: float = 0.000000000000000e+00
        CheckableNamedObject.__init__(self, pb2_object, channel)
        if FishbonesCollection.__custom_init__ is not None:
            FishbonesCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def append_fishbones(self, sub_locations: List[float]=[], drilling_type: DrillingType=DrillingType.STANDARD) -> Fishbones:
        """
        Append Fishbones

        Arguments:
            sub_locations (List[float]): 
            drilling_type (DrillingType): One of [STANDARD, EXTENDED, ACID_JETTING]
        Returns:
            Fishbones
        """
        return self._call_pdm_method_return_value("AppendFishbones", Fishbones, sub_locations=sub_locations, drilling_type=drilling_type)


    def fishbones(self) -> List[Fishbones]:
        """fishbonesSubs

        Returns:
             List[Fishbones]
        """
        return self.children("Fishbones", Fishbones)


    def set_fixed_end_location(self, location: float=0.000000000000000e+00) -> None:
        """
        

        Arguments:
            location (float): 
        Returns:
            
        """
        self._call_pdm_method_void("SetFixedEndLocation", location=location)


    def set_fixed_start_location(self, location: float=0.000000000000000e+00) -> None:
        """
        

        Arguments:
            location (float): 
        Returns:
            
        """
        self._call_pdm_method_void("SetFixedStartLocation", location=location)


class Fishbones(PdmObjectBase):
    """
    Fishbones is a completion type used to add multiple short laterals to the main well bore.

    Attributes:
        fixed_installation_rotation_angle (float):   Fixed Angle [deg]
        icd_count (int): ICDs per Sub
        icd_flow_coefficient (float): ICD Flow Coefficient
        icd_orifice_diameter (float): ICD Orifice Diameter [mm]
        lateral_build_angle (float): Build Angle [deg/m]
        lateral_count_per_sub (int): Laterals Per Sub
        lateral_diameter (float): Lateral Diameter
        lateral_exit_angle (float): Exit Angle [deg]
        lateral_install_success_fraction (float): Install Success Rate [0..1]
        lateral_length (str): Length(s) [m]
        lateral_open_hole_roghness_factor (float): Open Hole Roghness Factor [m]
        lateral_skin_factor (float): Lateral Skin Factor
        lateral_tubing_diameter (float): Tubing Diameter [mm]
        lateral_tubing_roghness_factor (float): Tubing Roghness Factor [m]
        subs_orientation_mode (SubsOrientationMode): One of [FIXED, RANDOM]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.fixed_installation_rotation_angle: float = 0.000000000000000e+00
        self.icd_count: int = 2
        self.icd_flow_coefficient: float = 1.500000000000000e+00
        self.icd_orifice_diameter: float = 7.000000000000000e+00
        self.lateral_build_angle: float = 6.000000000000000e+00
        self.lateral_count_per_sub: int = 3
        self.lateral_diameter: float = 1.250000000000000e+01
        self.lateral_exit_angle: float = 3.500000000000000e+01
        self.lateral_install_success_fraction: float = 1.000000000000000e+00
        self.lateral_length: str = "11.0"
        self.lateral_open_hole_roghness_factor: float = 1.000000000000000e-03
        self.lateral_skin_factor: float = 0.000000000000000e+00
        self.lateral_tubing_diameter: float = 8.000000000000000e+00
        self.lateral_tubing_roghness_factor: float = 1.000000000000000e-05
        self.subs_orientation_mode: SubsOrientationMode = SubsOrientationMode.RANDOM
        PdmObjectBase.__init__(self, pb2_object, channel)
        if Fishbones.__custom_init__ is not None:
            Fishbones.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class FormationFilter(CellPropertyFilter):
    """
    A cell filter selecting cells in the chosen formations

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        CellPropertyFilter.__init__(self, pb2_object, channel)
        if FormationFilter.__custom_init__ is not None:
            FormationFilter.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def selected_formation_names_internal(self, ) -> DataContainerString:
        """
        Names of the selected formations

        Arguments:
            
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("SelectedFormationNamesInternal", DataContainerString)


    def set_selected_formation_names(self, formation_names: List[str]=[]) -> None:
        """
        Select formations by name. Empty selects all

        Arguments:
            formation_names (List[str]): Formations to select. Empty selects all
        Returns:
            
        """
        self._call_pdm_method_void("SetSelectedFormationNames", formation_names=formation_names)


class FormationNames(PdmObjectBase):
    """
    Formation names imported from a .lyr or similar file

    Attributes:
        formation_names_file_name (Optional[str]): File Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.formation_names_file_name: Optional[str] = None
        PdmObjectBase.__init__(self, pb2_object, channel)
        if FormationNames.__custom_init__ is not None:
            FormationNames.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class FractureSurface(SurfaceInterface):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        SurfaceInterface.__init__(self, pb2_object, channel)
        if FractureSurface.__custom_init__ is not None:
            FractureSurface.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class FractureTemplateCollection(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if FractureTemplateCollection.__custom_init__ is not None:
            FractureTemplateCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def append_fracture_template(self, file_path: str="") -> StimPlanFractureTemplate:
        """
        Create a new StimPlan Fracture Template

        Arguments:
            file_path (str): File Path to StimPlan Contour File
        Returns:
            StimPlanFractureTemplate
        """
        return self._call_pdm_method_return_value("AppendFractureTemplate", StimPlanFractureTemplate, file_path=file_path)


    def append_thermal_fracture_template(self, file_path: str="") -> ThermalFractureTemplate:
        """
        Create a new Thermal Fracture Template

        Arguments:
            file_path (str): File Path to Thermal Fracture CSV File
        Returns:
            ThermalFractureTemplate
        """
        return self._call_pdm_method_return_value("AppendThermalFractureTemplate", ThermalFractureTemplate, file_path=file_path)


class GeoMechPart(CheckableNamedObject):
    """
    Attributes:
        part_id (int): Part Id
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.part_id: int = -1
        CheckableNamedObject.__init__(self, pb2_object, channel)
        if GeoMechPart.__custom_init__ is not None:
            GeoMechPart.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class GeoMechPartCollection(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if GeoMechPartCollection.__custom_init__ is not None:
            GeoMechPartCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def parts(self) -> List[GeoMechPart]:
        """Parts

        Returns:
             List[GeoMechPart]
        """
        return self.children("Parts", GeoMechPart)


class GeoMechResult(PdmObjectBase):
    """
    A geomechanical result definition

    Attributes:
        result_component_name (str): Component
        result_field_name (str): Field Name
        result_position_type (GeoMechResultPosition): One of [NODAL, ELEMENT_NODAL, INTEGRATION_POINT, ELEMENT_NODAL_FACE, FORMATION_NAMES, ELEMENT, WELLPATH_DERIVED, DIFFERENTIALS]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.result_component_name: str = ""
        self.result_field_name: str = ""
        self.result_position_type: GeoMechResultPosition = GeoMechResultPosition.NODAL
        PdmObjectBase.__init__(self, pb2_object, channel)
        if GeoMechResult.__custom_init__ is not None:
            GeoMechResult.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class GeoMechCellColors(GeoMechResult):
    """
    Geomechanical cell colors

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        GeoMechResult.__init__(self, pb2_object, channel)
        if GeoMechCellColors.__custom_init__ is not None:
            GeoMechCellColors.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class ViewWindow(PdmObjectBase):
    """
    The Base Class for all Views and Plots in ResInsight

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if ViewWindow.__custom_init__ is not None:
            ViewWindow.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def export_snapshot(self, export_folder: str="", prefix: str="", width: int=-1, height: int=-1, file_format: SnapshotFileFormat=SnapshotFileFormat.PNG) -> None:
        """
        Export a snapshot of the view or plot to a file

        Arguments:
            export_folder (str): Folder to export to. Defaults to the 'snapshots' folder next to the project file.
            prefix (str): Prefix for the generated file name
            width (int): Image width in pixels. Use -1 for the current size.
            height (int): Image height in pixels. Use -1 for the current size.
            file_format (SnapshotFileFormat): One of [PNG, PDF]
        Returns:
            
        """
        self._call_pdm_method_void("exportSnapshot", export_folder=export_folder, prefix=prefix, width=width, height=height, file_format=file_format)


class View(ViewWindow):
    """
    Attributes:
        background_color (str): Background
        camera_matrix (List[float]): Camera Matrix
        camera_point_of_interest (List[float]): Camera Point of Interest
        current_time_step (int): Current Time Step
        disable_lighting (bool): Disable Results Lighting
        grid_z_scale (float): Z Scale
        id (int): View ID
        mesh_mode (MeshMode): One of [FULL_MESH, FAULTS_MESH, NO_MESH]
        perspective_projection (bool): Perspective Projection
        show_grid_box (bool): Show Grid Box
        show_z_scale (bool): Show Z Scale Label
        surface_mode (SurfaceMode): One of [SURFACE, FAULTS, NO_SURFACE]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.background_color: str = "#b0c4de"
        self.camera_matrix: List[float] = [1.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00, 1.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00, 1.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00, 1.000000000000000e+00]
        self.camera_point_of_interest: List[float] = [0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00]
        self.current_time_step: int = 0
        self.disable_lighting: bool = False
        self.grid_z_scale: float = 5.000000000000000e+00
        self.id: int = -1
        self.mesh_mode: MeshMode = MeshMode.FULL_MESH
        self.perspective_projection: bool = True
        self.show_grid_box: bool = True
        self.show_z_scale: bool = True
        self.surface_mode: SurfaceMode = SurfaceMode.SURFACE
        ViewWindow.__init__(self, pb2_object, channel)
        if View.__custom_init__ is not None:
            View.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def clone(self, ) -> View:
        """
        Clone the view and add the copy to the same case

        Arguments:
            
        Returns:
            View
        """
        return self._call_pdm_method_return_value("clone", View)


    def export_contour_map_to_text(self, export_file_name: str="", export_local_coordinates: bool=False, undefined_value_label: str="NaN", exclude_undefined_values: bool=False) -> None:
        """
        Export the contour map of a contour map view to a text file

        Arguments:
            export_file_name (str): Full path of the file to write
            export_local_coordinates (bool): Export local coordinates instead of UTM
            undefined_value_label (str): Text written for undefined values
            exclude_undefined_values (bool): Skip undefined values
        Returns:
            
        """
        self._call_pdm_method_void("exportContourMapToText", export_file_name=export_file_name, export_local_coordinates=export_local_coordinates, undefined_value_label=undefined_value_label, exclude_undefined_values=exclude_undefined_values)


    def fly_to_object(self, object: Optional[PdmObjectBase]=None, timeout: float=5.000000000000000e+00) -> None:
        """
        Move the camera to an object, like Fly to Object in the GUI

        Arguments:
            object (Optional[PdmObjectBase]): Object to fly to, such as a surface, a simulation well, a fracture or a perforation interval
            timeout (float): Seconds to wait for pending display model updates and redraws to finish before an error is reported. Use -1 to return immediately without waiting (asynchronous update)
        Returns:
            
        """
        self._call_pdm_method_void("flyToObject", object=object, timeout=timeout)


    def set_camera(self, azimuth: float=0.000000000000000e+00, tilt: float=0.000000000000000e+00, zoom: float=1.000000000000000e+00, timeout: float=5.000000000000000e+00) -> None:
        """
        Orbit the camera around the center of the view (point of interest) with the given azimuth, tilt and zoom

        Arguments:
            azimuth (float): Compass bearing of the viewing direction in degrees, from 0 to 360 (0 = looking north, 90 = looking east)
            tilt (float): Angle in degrees between the viewing direction and straight down, from 0 to 180 (0 = looking down, 90 = horizontal)
            zoom (float): Zoom factor from 0.001 to 1000 relative to the current distance to the center of the view. 1 keeps the distance, larger values move the camera closer
            timeout (float): Seconds to wait for pending display model updates and redraws to finish before an error is reported. Use -1 to return immediately without waiting (asynchronous update)
        Returns:
            
        """
        self._call_pdm_method_void("setCamera", azimuth=azimuth, tilt=tilt, zoom=zoom, timeout=timeout)


    def set_grid_cells_visible(self, visible: bool=True) -> None:
        """
        Show or hide the grid cells in this view

        Arguments:
            visible (bool): 
        Returns:
            
        """
        self._call_pdm_method_void("set_grid_cells_visible", visible=visible)


    def set_polygon_visible(self, polygon: Optional[Polygon]=None, visible: bool=True) -> None:
        """
        Set polygon visibility in this view

        Arguments:
            polygon (Optional[Polygon]): 
            visible (bool): 
        Returns:
            
        """
        self._call_pdm_method_void("set_polygon_visible", polygon=polygon, visible=visible)


    def set_surface_property(self, surface: Optional[SurfaceInterface]=None, property_name: str="") -> None:
        """
        Set the surface property shown in this view

        Arguments:
            surface (Optional[SurfaceInterface]): 
            property_name (str): 
        Returns:
            
        """
        self._call_pdm_method_void("set_surface_property", surface=surface, property_name=property_name)


    def set_surface_visible(self, surface: Optional[SurfaceInterface]=None, visible: bool=True) -> None:
        """
        Set surface visibility in this view

        Arguments:
            surface (Optional[SurfaceInterface]): 
            visible (bool): 
        Returns:
            
        """
        self._call_pdm_method_void("set_surface_visible", surface=surface, visible=visible)


    def set_time_step(self, time_step: int=0) -> None:
        """
        Set the current time step of the view

        Arguments:
            time_step (int): Zero-based time step index
        Returns:
            
        """
        self._call_pdm_method_void("setTimeStep", time_step=time_step)


    def set_view_from(self, view_from: ViewFrom=ViewFrom.TOP, timeout: float=5.000000000000000e+00) -> None:
        """
        Look at the center of the model from a standard side, like the View From commands in the GUI

        Arguments:
            view_from (ViewFrom): One of [NORTH, SOUTH, EAST, WEST, TOP, BOTTOM]
            timeout (float): Seconds to wait for pending display model updates and redraws to finish before an error is reported. Use -1 to return immediately without waiting (asynchronous update)
        Returns:
            
        """
        self._call_pdm_method_void("setViewFrom", view_from=view_from, timeout=timeout)


    def wait_for_updates(self, timeout: float=5.000000000000000e+00) -> None:
        """
        Wait until pending display model updates and redraws of the view are finished

        Arguments:
            timeout (float): Seconds to wait for pending display model updates and redraws to finish before an error is reported. Use -1 to return immediately without waiting (asynchronous update)
        Returns:
            
        """
        self._call_pdm_method_void("waitForUpdates", timeout=timeout)


    def zoom_all(self, timeout: float=5.000000000000000e+00) -> None:
        """
        Move the camera so that the whole model is visible

        Arguments:
            timeout (float): Seconds to wait for pending display model updates and redraws to finish before an error is reported. Use -1 to return immediately without waiting (asynchronous update)
        Returns:
            
        """
        self._call_pdm_method_void("zoomAll", timeout=timeout)


class GeoMechView(View):
    """
    The Geomechanical 3d View

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        View.__init__(self, pb2_object, channel)
        if GeoMechView.__custom_init__ is not None:
            GeoMechView.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def cell_result(self) -> Optional[GeoMechCellColors]:
        """Color Result

        Returns:
             GeoMechCellColors
        """
        children = self.children("CellResult", GeoMechCellColors)
        return children[0] if len(children) > 0 else None


class GridCaseSurface(SurfaceInterface):
    """
    Attributes:
        include_inactive_cells (bool): Include Inactive Cells
        slice_index (int): Slice Index (K)
        source_case (Optional[Case]): Source Case
        watertight (bool): Watertight Surface (fill gaps)
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.include_inactive_cells: bool = False
        self.slice_index: int = 1
        self.source_case: Optional[Case] = None
        self.watertight: bool = False
        SurfaceInterface.__init__(self, pb2_object, channel)
        if GridCaseSurface.__custom_init__ is not None:
            GridCaseSurface.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class GridSummaryCase(SummaryCase):
    """
    A Summary Case based on extracting grid data.

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        SummaryCase.__init__(self, pb2_object, channel)
        if GridSummaryCase.__custom_init__ is not None:
            GridSummaryCase.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class PlotWindow(ViewWindow):
    """
    The Abstract base class for all MDI Windows in the Plot Window

    Attributes:
        id (int): View ID
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.id: int = -1
        ViewWindow.__init__(self, pb2_object, channel)
        if PlotWindow.__custom_init__ is not None:
            PlotWindow.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class Plot(PlotWindow):
    """
    The Abstract Base Class for all Plot Objects

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PlotWindow.__init__(self, pb2_object, channel)
        if Plot.__custom_init__ is not None:
            Plot.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class HistogramPlot(Plot):
    """
    A Histogram Plot

    Attributes:
        is_using_auto_name (bool): Auto Title
        normalize_curve_y_values (bool): Normalize all curves
        plot_description (str): Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.is_using_auto_name: bool = True
        self.normalize_curve_y_values: bool = False
        self.plot_description: str = "Histogram Plot"
        Plot.__init__(self, pb2_object, channel)
        if HistogramPlot.__custom_init__ is not None:
            HistogramPlot.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellLog(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellLog.__custom_init__ is not None:
            WellLog.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def channel_names_internal(self, ) -> DataContainerString:
        """
        Channel names for this well log.

        Arguments:
            
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("ChannelNamesInternal", DataContainerString)


    def read_well_log_data_internal(self, measured_depth_key: str="", tvd_msl_key: str="", tvd_rkb_key: str="", channel_keys_csv: str="") -> None:
        """
        Read Well Log Data

        Arguments:
            measured_depth_key (str): 
            tvd_msl_key (str): 
            tvd_rkb_key (str): 
            channel_keys_csv (str): 
        Returns:
            
        """
        self._call_pdm_method_void("ReadWellLogDataInternal", measured_depth_key=measured_depth_key, tvd_msl_key=tvd_msl_key, tvd_rkb_key=tvd_rkb_key, channel_keys_csv=channel_keys_csv)


class ImportedWellLog(WellLog):
    """
    ImportedWellLog

    Attributes:
        name (str): Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.name: str = ""
        WellLog.__init__(self, pb2_object, channel)
        if ImportedWellLog.__custom_init__ is not None:
            ImportedWellLog.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellEvent(PdmObjectBase):
    """
    WellEvent

    Attributes:
        comment (str): Comment
        well_path (Optional[WellPath]): Well Path
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.comment: str = ""
        self.well_path: Optional[WellPath] = None
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellEvent.__custom_init__ is not None:
            WellEvent.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class InsertDateEvent(WellEvent):
    """
    InsertDateEvent

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        WellEvent.__init__(self, pb2_object, channel)
        if InsertDateEvent.__custom_init__ is not None:
            InsertDateEvent.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class IntersectionCollection(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if IntersectionCollection.__custom_init__ is not None:
            IntersectionCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class KeywordEvent(WellEvent):
    """
    KeywordEvent

    Attributes:
        keyword_name (str): Keyword Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.keyword_name: str = ""
        WellEvent.__init__(self, pb2_object, channel)
        if KeywordEvent.__custom_init__ is not None:
            KeywordEvent.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellPath(PdmObjectBase):
    """
    A ResInsight Well Path

    Attributes:
        name (str): Name
        well_path_color (str): Well Path Color
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.name: str = ""
        self.well_path_color: str = "#ff55ff"
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellPath.__custom_init__ is not None:
            WellPath.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_fracture(self, measured_depth: float=0.000000000000000e+00, stim_plan_fracture_template: Optional[StimPlanFractureTemplate]=None, align_dip: bool=False, eclipse_case: Optional[Reservoir]=None) -> WellPathFracture:
        """
        Add StimPlan Fracture

        Arguments:
            measured_depth (float): 
            stim_plan_fracture_template (Optional[StimPlanFractureTemplate]): StimPlan Fracture Template
            align_dip (bool): 
            eclipse_case (Optional[Reservoir]): Eclipse Case
        Returns:
            WellPathFracture
        """
        return self._call_pdm_method_return_value("AddFracture", WellPathFracture, measured_depth=measured_depth, stim_plan_fracture_template=stim_plan_fracture_template, align_dip=align_dip, eclipse_case=eclipse_case)


    def add_icv_valve(self, measured_depth: float=0.000000000000000e+00) -> WellPathValve:
        """
        Add ICV Valve

        Arguments:
            measured_depth (float): 
        Returns:
            WellPathValve
        """
        return self._call_pdm_method_return_value("AddIcvValve", WellPathValve, measured_depth=measured_depth)


    def add_thermal_fracture(self, measured_depth: float=0.000000000000000e+00, fracture_template: Optional[ThermalFractureTemplate]=None, place_using_template_data: bool=True) -> WellPathFracture:
        """
        Add Thermal Fracture

        Arguments:
            measured_depth (float): 
            fracture_template (Optional[ThermalFractureTemplate]): Thermal Fracture Template
            place_using_template_data (bool): 
        Returns:
            WellPathFracture
        """
        return self._call_pdm_method_return_value("AddThermalFracture", WellPathFracture, measured_depth=measured_depth, fracture_template=fracture_template, place_using_template_data=place_using_template_data)


    def add_well_log_internal(self, name: str="", measured_depth_key: str="", channel_keys_csv: str="", tvd_msl_key: str="", tvd_rkb_key: str="") -> ImportedWellLog:
        """
        Add Well Log

        Arguments:
            name (str): 
            measured_depth_key (str): 
            channel_keys_csv (str): 
            tvd_msl_key (str): 
            tvd_rkb_key (str): 
        Returns:
            ImportedWellLog
        """
        return self._call_pdm_method_return_value("AddWellLogInternal", ImportedWellLog, name=name, measured_depth_key=measured_depth_key, channel_keys_csv=channel_keys_csv, tvd_msl_key=tvd_msl_key, tvd_rkb_key=tvd_rkb_key)


    def append_fishbones(self, sub_locations: List[float]=[], drilling_type: DrillingType=DrillingType.STANDARD) -> Optional[Fishbones]:
        """
        Append Fishbones

        Arguments:
            sub_locations (List[float]): 
            drilling_type (DrillingType): One of [STANDARD, EXTENDED, ACID_JETTING]
        Returns:
            Fishbones
        """
        return self._call_pdm_method_return_optional_value("AppendFishbones", Fishbones, sub_locations=sub_locations, drilling_type=drilling_type)


    def append_lateral_from_geometry(self, well_path_lateral: Optional[WellPath]=None) -> None:
        """
        

        Arguments:
            well_path_lateral (Optional[WellPath]): Well Path Lateral
        Returns:
            
        """
        self._call_pdm_method_void("AppendLateralFromGeometry", well_path_lateral=well_path_lateral)


    def append_perforation_interval(self, start_md: float=0.000000000000000e+00, end_md: float=0.000000000000000e+00, diameter: float=0.000000000000000e+00, skin_factor: float=0.000000000000000e+00) -> Perforation:
        """
        Append Perforation Interval

        Arguments:
            start_md (float): Start Measured Depth
            end_md (float): End Measured Depth
            diameter (float): Diameter
            skin_factor (float): Skin Factor
        Returns:
            Perforation
        """
        return self._call_pdm_method_return_value("AppendPerforationInterval", Perforation, start_md=start_md, end_md=end_md, diameter=diameter, skin_factor=skin_factor)


    def completion_settings(self) -> Optional[WellPathCompletionSettings]:
        """Completion Settings

        Returns:
             WellPathCompletionSettings
        """
        children = self.children("CompletionSettings", WellPathCompletionSettings)
        return children[0] if len(children) > 0 else None


    def completions(self) -> Optional[WellPathCompletions]:
        """Completions

        Returns:
             WellPathCompletions
        """
        children = self.children("Completions", WellPathCompletions)
        return children[0] if len(children) > 0 else None


    def enable_outlet_valve(self, enable: bool=False, icv_template: Optional[ValveTemplate]=None, use_custom_valve_md: bool=False, custom_valve_md: float=0.000000000000000e+00) -> Optional[WellPathValve]:
        """
        Enable Outlet Valve

        Arguments:
            enable (bool): 
            icv_template (Optional[ValveTemplate]): 
            use_custom_valve_md (bool): 
            custom_valve_md (float): 
        Returns:
            WellPathValve
        """
        return self._call_pdm_method_return_optional_value("EnableOutletValve", WellPathValve, enable=enable, icv_template=icv_template, use_custom_valve_md=use_custom_valve_md, custom_valve_md=custom_valve_md)


    def export_geometry(self, export_folder: str="", md_step_size: float=5.000000000000000e+00) -> None:
        """
        Export the well path geometry to a .dev file named after the well path

        Arguments:
            export_folder (str): Folder to write the .dev file to. Created if it does not exist.
            md_step_size (float): Resolution of the exported well path along measured depth
        Returns:
            
        """
        self._call_pdm_method_void("exportGeometry", export_folder=export_folder, md_step_size=md_step_size)


    def extract_well_path_properties_internal(self, resampling_interval: float=1.000000000000000e+01, case: Optional[Reservoir]=None, coordinate_x: str="", coordinate_y: str="", coordinate_z: str="", measured_depth: str="", azimuth: str="", inclination: str="", dogleg: str="") -> None:
        """
        Extract Well Path Properties

        Arguments:
            resampling_interval (float): 
            case (Optional[Reservoir]): Optional case. For a well path ensemble, the geometry for this realization is used
            coordinate_x (str): 
            coordinate_y (str): 
            coordinate_z (str): 
            measured_depth (str): 
            azimuth (str): 
            inclination (str): 
            dogleg (str): 
        Returns:
            
        """
        self._call_pdm_method_void("ExtractWellPathPropertiesInternal", resampling_interval=resampling_interval, case=case, coordinate_x=coordinate_x, coordinate_y=coordinate_y, coordinate_z=coordinate_z, measured_depth=measured_depth, azimuth=azimuth, inclination=inclination, dogleg=dogleg)


    def parent_branch(self, ) -> Optional[WellPath]:
        """
        Parent Branch

        Arguments:
            
        Returns:
            WellPath
        """
        return self._call_pdm_method_return_optional_value("ParentBranch", WellPath)


    def segment_collection(self, ) -> Optional[SegmentCollection]:
        """
        Segment Collection

        Arguments:
            
        Returns:
            SegmentCollection
        """
        return self._call_pdm_method_return_optional_value("SegmentCollection", SegmentCollection)


    def tie_in(self, ) -> Optional[WellPathTimeIn]:
        """
        Well Path Tie-In Settings

        Arguments:
            
        Returns:
            WellPathTimeIn
        """
        return self._call_pdm_method_return_optional_value("TieIn", WellPathTimeIn)


    def well_logs(self) -> List[WellLog]:
        """Well Logs

        Returns:
             List[WellLog]
        """
        return self.children("WellLogs", WellLog)


class ModeledWellPath(WellPath):
    """
    A Well Path created interactively in ResInsight

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        WellPath.__init__(self, pb2_object, channel)
        if ModeledWellPath.__custom_init__ is not None:
            ModeledWellPath.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def append_lateral(self, tie_in_depth: float=0.000000000000000e+00, lateral_name: str="") -> ModeledWellPath:
        """
        Append Well Path Lateral

        Arguments:
            tie_in_depth (float): Measured Depth on the Parent Well Path
            lateral_name (str): Lateral Name
        Returns:
            ModeledWellPath
        """
        return self._call_pdm_method_return_value("AppendLateral", ModeledWellPath, tie_in_depth=tie_in_depth, lateral_name=lateral_name)


    def duplicate(self, ) -> Optional[ModeledWellPath]:
        """
        Duplicate

        Arguments:
            
        Returns:
            ModeledWellPath
        """
        return self._call_pdm_method_return_optional_value("Duplicate", ModeledWellPath)


    def well_path_geometry(self) -> Optional[WellPathGeometry]:
        """Trajectory

        Returns:
             WellPathGeometry
        """
        children = self.children("WellPathGeometry", WellPathGeometry)
        return children[0] if len(children) > 0 else None


class MultiPlot(PlotWindow):
    """
    Attributes:
        number_of_columns (NumberOfColumns): One of [1, 2, 3, 4]
        rows_per_page (RowsPerPage): One of [1, 2, 3, 4]
        use_common_legend (bool): Use Common Legend
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.number_of_columns: NumberOfColumns = NumberOfColumns._2
        self.rows_per_page: RowsPerPage = RowsPerPage._2
        self.use_common_legend: bool = False
        PlotWindow.__init__(self, pb2_object, channel)
        if MultiPlot.__custom_init__ is not None:
            MultiPlot.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class MultiSummaryPlot(MultiPlot):
    """
    Attributes:
        notes (str): Notes
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.notes: str = ""
        MultiPlot.__init__(self, pb2_object, channel)
        if MultiSummaryPlot.__custom_init__ is not None:
            MultiSummaryPlot.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def append_subplot(self, summary_cases: List[SummaryCase]=[], ensembles: List[SummaryEnsemble]=[], address: str="") -> SummaryPlot:
        """
        Append a new subplot to the summary plot

        Arguments:
            summary_cases (List[SummaryCase]): Summary Cases
            ensembles (List[SummaryEnsemble]): Ensembles plotted together in the subplot
            address (str): Formatted address string specifying the plot options
        Returns:
            SummaryPlot
        """
        return self._call_pdm_method_return_value("AppendSubplot", SummaryPlot, summary_cases=summary_cases, ensembles=ensembles, address=address)


class NonDarcyPerforationParameters(PdmObjectBase):
    """
    Attributes:
        gas_viscosity (float): <html>Gas Viscosity (&mu;)</html> [cP]
        grid_permeability_scaling_factor (float): <html>Grid Permeability Scaling Factor (K<sub>r</sub>) [0..1]</html>
        inertial_coefficient (float): <html>Inertial Coefficient (&beta;<sub>0</sub>)</html> [Forch. unit]
        non_darcy_flow_type (NonDarcyFlowType): One of [None, Computed, UserDefined]
        permeability_scaling_factor (float): Permeability Scaling Factor (B)
        porosity_scaling_factor (float): Porosity Scaling Factor (C)
        relative_gas_density (float): <html>Relative Gas Density (&gamma;)</html>
        user_defined_d_factor (float): D Factor
        well_radius (float): <html>Well Radius (r<sub>w</sub>)</html> [m]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.gas_viscosity: float = 2.000000000000000e-02
        self.grid_permeability_scaling_factor: float = 1.000000000000000e+00
        self.inertial_coefficient: float = 8.839000000000000e+02
        self.non_darcy_flow_type: NonDarcyFlowType = NonDarcyFlowType.None_
        self.permeability_scaling_factor: float = -1.104500000000000e+00
        self.porosity_scaling_factor: float = 0.000000000000000e+00
        self.relative_gas_density: float = 8.000000000000000e-01
        self.user_defined_d_factor: float = 1.000000000000000e+00
        self.well_radius: float = 1.080000000000000e-01
        PdmObjectBase.__init__(self, pb2_object, channel)
        if NonDarcyPerforationParameters.__custom_init__ is not None:
            NonDarcyPerforationParameters.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class NonNetLayers(PdmObjectBase):
    """
    Attributes:
        cutoff (float): Cutoff
        facies (str): Facies
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.cutoff: float = 0.000000000000000e+00
        self.facies: str = ""
        PdmObjectBase.__init__(self, pb2_object, channel)
        if NonNetLayers.__custom_init__ is not None:
            NonNetLayers.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def facies_definition(self) -> Optional[EclipseResult]:
        """

        Returns:
             EclipseResult
        """
        children = self.children("FaciesDefinition", EclipseResult)
        return children[0] if len(children) > 0 else None


class OsduWellLog(WellLog):
    """
    Attributes:
        name (str): 
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.name: str = ""
        WellLog.__init__(self, pb2_object, channel)
        if OsduWellLog.__custom_init__ is not None:
            OsduWellLog.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class OsduWellPath(WellPath):
    """
    Well Path Loaded From Osdu

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        WellPath.__init__(self, pb2_object, channel)
        if OsduWellPath.__custom_init__ is not None:
            OsduWellPath.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class Perforation(CheckableNamedObject):
    """
    Attributes:
        completion_number (int): Completion Number
        diameter (float): Diameter
        end_measured_depth (float): End MD
        skin_factor (float): Skin Factor
        start_measured_depth (float): Start MD
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.completion_number: int = 0
        self.diameter: float = 2.160000000000000e-01
        self.end_measured_depth: float = 0.000000000000000e+00
        self.skin_factor: float = 0.000000000000000e+00
        self.start_measured_depth: float = 0.000000000000000e+00
        CheckableNamedObject.__init__(self, pb2_object, channel)
        if Perforation.__custom_init__ is not None:
            Perforation.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_filter(self, filter: Optional[CellFilter]=None) -> None:
        """
        Set the cell filter associated with this perforation interval (replaces any existing filter)

        Arguments:
            filter (Optional[CellFilter]): Cell Filter
        Returns:
            
        """
        self._call_pdm_method_void("AddFilter", filter=filter)


    def add_valve(self, start_md: float=0.000000000000000e+00, end_md: float=0.000000000000000e+00, valve_count: int=1, template: Optional[ValveTemplate]=None) -> WellPathValve:
        """
        Add StimPlan Fracture

        Arguments:
            start_md (float): 
            end_md (float): 
            valve_count (int): 
            template (Optional[ValveTemplate]): Valve Template
        Returns:
            WellPathValve
        """
        return self._call_pdm_method_return_value("AddValve", WellPathValve, start_md=start_md, end_md=end_md, valve_count=valve_count, template=template)


    def cell_filter(self, ) -> Optional[CellFilter]:
        """
        Cell filter associated with this perforation interval, or null if none

        Arguments:
            
        Returns:
            CellFilter
        """
        return self._call_pdm_method_return_optional_value("cell_filter", CellFilter)


    def valves(self) -> List[WellPathValve]:
        """Valves

        Returns:
             List[WellPathValve]
        """
        return self.children("Valves", WellPathValve)


class PerforationCollection(CheckableNamedObject):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        CheckableNamedObject.__init__(self, pb2_object, channel)
        if PerforationCollection.__custom_init__ is not None:
            PerforationCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def non_darcy_parameters(self) -> Optional[NonDarcyPerforationParameters]:
        """Non-Darcy Parameters

        Returns:
             NonDarcyPerforationParameters
        """
        children = self.children("NonDarcyParameters", NonDarcyPerforationParameters)
        return children[0] if len(children) > 0 else None


    def perforations(self) -> List[Perforation]:
        """Perforations

        Returns:
             List[Perforation]
        """
        return self.children("Perforations", Perforation)


class PointBasedWellPath(WellPath):
    """
    PointBasedWellPath

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        WellPath.__init__(self, pb2_object, channel)
        if PointBasedWellPath.__custom_init__ is not None:
            PointBasedWellPath.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class Polygon(NamedObject):
    """
    Attributes:
        coordinates (List[List[float]]): Points
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.coordinates: List[List[float]] = []
        NamedObject.__init__(self, pb2_object, channel)
        if Polygon.__custom_init__ is not None:
            Polygon.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def appearance(self) -> Optional[RimPolygonAppearance]:
        """Appearance

        Returns:
             RimPolygonAppearance
        """
        children = self.children("Appearance", RimPolygonAppearance)
        return children[0] if len(children) > 0 else None


class RimPolygonContainer(PdmNestedCollectionBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmNestedCollectionBase.__init__(self, pb2_object, channel)
        if RimPolygonContainer.__custom_init__ is not None:
            RimPolygonContainer.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class PolygonCollection(RimPolygonContainer):
    """
    Attributes:
        polygon_collection_name (str): Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.polygon_collection_name: str = "Polygons"
        RimPolygonContainer.__init__(self, pb2_object, channel)
        if PolygonCollection.__custom_init__ is not None:
            PolygonCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_folder(self, folder_name: str="Folder", on_name_conflict: NameConflictPolicy=NameConflictPolicy.FAIL) -> PolygonCollection:
        """
        Add a new folder. Raises an error on a folder that cannot hold folders: an imported polygon file, or a cloud polygon source, folder or address

        Arguments:
            folder_name (str): New folder name
            on_name_conflict (NameConflictPolicy): One of [FAIL, AUTO_RENAME, OVERWRITE]
        Returns:
            PolygonCollection
        """
        return self._call_pdm_method_return_value("AddFolder", PolygonCollection, folder_name=folder_name, on_name_conflict=on_name_conflict)


    def create_polygon(self, name: str="", coordinates: List[List[float]]=[], on_name_conflict: NameConflictPolicy=NameConflictPolicy.FAIL) -> Polygon:
        """
        Create and Add New Polygon

        Arguments:
            name (str): 
            coordinates (List[List[float]]): 
            on_name_conflict (NameConflictPolicy): One of [FAIL, AUTO_RENAME, OVERWRITE]
        Returns:
            Polygon
        """
        return self._call_pdm_method_return_value("CreatePolygon", Polygon, name=name, coordinates=coordinates, on_name_conflict=on_name_conflict)


    def import_polygon_file(self, file_name: str="", name: str="", on_name_conflict: NameConflictPolicy=NameConflictPolicy.FAIL) -> Polygon:
        """
        Import polygons from file into a new folder. The folder is named after the file unless a name is given. Returns the first polygon in the file

        Arguments:
            file_name (str): Polygon file (*.pol, *.dat, *.txt, *.csv)
            name (str): Name of the new folder. A file with a single polygon also gives the polygon this name. Defaults to the file name
            on_name_conflict (NameConflictPolicy): One of [FAIL, AUTO_RENAME, OVERWRITE]
        Returns:
            Polygon
        """
        return self._call_pdm_method_return_value("ImportPolygonFile", Polygon, file_name=file_name, name=name, on_name_conflict=on_name_conflict)


    def polygons(self) -> List[Polygon]:
        """Polygons

        Returns:
             List[Polygon]
        """
        return self.children("Polygons", Polygon)


    def sub_collections(self) -> List[RimPolygonContainer]:
        """Subcollections

        Returns:
             List[RimPolygonContainer]
        """
        return self.children("SubCollections", RimPolygonContainer)


class PressureTable(PdmObjectBase):
    """
    Attributes:
        pressure_date (str): Pressure Date
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.pressure_date: str = ""
        PdmObjectBase.__init__(self, pb2_object, channel)
        if PressureTable.__custom_init__ is not None:
            PressureTable.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_pressure(self, depth: float=0.000000000000000e+00, initial_pressure: float=0.000000000000000e+00, pressure: float=0.000000000000000e+00) -> PressureTableItem:
        """
        Add pressure data to pressure table.

        Arguments:
            depth (float): Depth: TVDMSL [m]
            initial_pressure (float): Initial Pressure [Bar]
            pressure (float): Pressure [Bar]
        Returns:
            PressureTableItem
        """
        return self._call_pdm_method_return_value("AddPressure", PressureTableItem, depth=depth, initial_pressure=initial_pressure, pressure=pressure)


    def items(self) -> List[PressureTableItem]:
        """Pressure Table Items

        Returns:
             List[PressureTableItem]
        """
        return self.children("Items", PressureTableItem)


class PressureTableItem(PdmObjectBase):
    """
    Attributes:
        depth (float): Depth TVDMSL [m]
        initial_pressure (float): Initial Pressure [Bar]
        pressure (float): Pressure [Bar]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.depth: float = 0.000000000000000e+00
        self.initial_pressure: float = 0.000000000000000e+00
        self.pressure: float = 0.000000000000000e+00
        PdmObjectBase.__init__(self, pb2_object, channel)
        if PressureTableItem.__custom_init__ is not None:
            PressureTableItem.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class RawTextEvent(WellEvent):
    """
    RawTextEvent

    Attributes:
        anchor_keyword (str): Anchor Keyword
        placement (Placement): One of [AFTER_DATE, BEFORE_KEYWORD, AFTER_KEYWORD, END_OF_DATE]
        priority (int): Priority
        text (str): Text
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.anchor_keyword: str = ""
        self.placement: Placement = Placement.AFTER_DATE
        self.priority: int = 0
        self.text: str = ""
        WellEvent.__init__(self, pb2_object, channel)
        if RawTextEvent.__custom_init__ is not None:
            RawTextEvent.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class RegularSurface(SurfaceInterface):
    """
    Attributes:
        depth (float): Depth
        depth_property (str): Depth Property
        increment_x (float): Increment X
        increment_y (float): Increment Y
        nx (int): Nx
        ny (int): Ny
        origin_x (float): Origin X
        origin_y (float): Origin Y
        rotation (float): Rotation
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.depth: float = 0.000000000000000e+00
        self.depth_property: str = "FIXED_DEPTH"
        self.increment_x: float = 2.000000000000000e+01
        self.increment_y: float = 2.000000000000000e+01
        self.nx: int = 10
        self.ny: int = 10
        self.origin_x: float = 0.000000000000000e+00
        self.origin_y: float = 0.000000000000000e+00
        self.rotation: float = 0.000000000000000e+00
        SurfaceInterface.__init__(self, pb2_object, channel)
        if RegularSurface.__custom_init__ is not None:
            RegularSurface.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def get_property_to_key(self, name: str="", value_key: str="") -> None:
        """
        Get property to key.

        Arguments:
            name (str): Name
            value_key (str): Key Value
        Returns:
            
        """
        self._call_pdm_method_void("GetPropertyToKey", name=name, value_key=value_key)


    def property_names(self, ) -> DataContainerString:
        """
        Property Names.

        Arguments:
            
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("PropertyNames", DataContainerString)


    def set_property_as_depth(self, name: str="") -> None:
        """
        Set property as depth.

        Arguments:
            name (str): Name
        Returns:
            
        """
        self._call_pdm_method_void("SetPropertyAsDepth", name=name)


    def set_property_from_key(self, name: str="", value_key: str="") -> None:
        """
        Set property from key.

        Arguments:
            name (str): Name
            value_key (str): Key Value
        Returns:
            
        """
        self._call_pdm_method_void("SetPropertyFromKey", name=name, value_key=value_key)


class RegularFileSurface(RegularSurface):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        RegularSurface.__init__(self, pb2_object, channel)
        if RegularFileSurface.__custom_init__ is not None:
            RegularFileSurface.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class GeoMechCase(Case):
    """
    The Abaqus Based GeoMech Case

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        Case.__init__(self, pb2_object, channel)
        if GeoMechCase.__custom_init__ is not None:
            GeoMechCase.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def create_well_bore_stability_plot(self, well_path: Optional[WellPath]=None, time_step: int=0) -> WellBoreStabilityPlot:
        """
        Create a Well Bore Stability plot for a well path in this case

        Arguments:
            well_path (Optional[WellPath]): Well path to create the plot for
            time_step (int): Zero-based time step index
        Returns:
            WellBoreStabilityPlot
        """
        return self._call_pdm_method_return_value("createWellBoreStabilityPlot", WellBoreStabilityPlot, well_path=well_path, time_step=time_step)


    def read_result_values_internal(self, result_position: GeoMechResultPosition=GeoMechResultPosition.ELEMENT_NODAL, field_name: str="", component_name: str="", time_step: int=0, frame_index: int=-1, key: str="") -> None:
        """
        Read GeoMech result values

        Arguments:
            result_position (GeoMechResultPosition): One of [NODAL, ELEMENT_NODAL, INTEGRATION_POINT, ELEMENT_NODAL_FACE, FORMATION_NAMES, ELEMENT, WELLPATH_DERIVED, DIFFERENTIALS]
            field_name (str): 
            component_name (str): 
            time_step (int): Zero-based time step index
            frame_index (int): Zero-based frame index. Negative selects the last frame
            key (str): 
        Returns:
            
        """
        self._call_pdm_method_void("ReadResultValuesInternal", result_position=result_position, field_name=field_name, component_name=component_name, time_step=time_step, frame_index=frame_index, key=key)


    def result_names_internal(self, result_position: GeoMechResultPosition=GeoMechResultPosition.ELEMENT_NODAL) -> DataContainerString:
        """
        Result names for this case.

        Arguments:
            result_position (GeoMechResultPosition): One of [NODAL, ELEMENT_NODAL, INTEGRATION_POINT, ELEMENT_NODAL_FACE, FORMATION_NAMES, ELEMENT, WELLPATH_DERIVED, DIFFERENTIALS]
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("ResultNamesInternal", DataContainerString, result_position=result_position)


    def time_step_strings_internal(self, ) -> DataContainerString:
        """
        Time step strings for this case.

        Arguments:
            
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("TimeStepStringsInternal", DataContainerString)


    def views(self) -> List[GeoMechView]:
        """All GeoMech Views in the Case

        Returns:
             List[GeoMechView]
        """
        return self.children("Views", GeoMechView)


class Project(PdmObjectBase):
    """
    The ResInsight Project

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if Project.__custom_init__ is not None:
            Project.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def create_generic_view(self, name: str="") -> GenericView:
        """
        Create a case-less 3D view

        Arguments:
            name (str): 
        Returns:
            GenericView
        """
        return self._call_pdm_method_return_value("createGenericView", GenericView, name=name)


    def create_grid_case_group(self, case_paths: List[str]=[]) -> GridCaseGroup:
        """
        Create a grid case group from a list of grid files with identical grids

        Arguments:
            case_paths (List[str]): Paths to the grid files
        Returns:
            GridCaseGroup
        """
        return self._call_pdm_method_return_value("createGridCaseGroup", GridCaseGroup, case_paths=case_paths)


    def create_grid_from_key_values(self, name: str="", nx: int=0, ny: int=0, nz: int=0, coord_key: str="", zcorn_key: str="", actnum_key: str="") -> CornerPointCase:
        """
        Create Grid From Key Values

        Arguments:
            name (str): 
            nx (int): 
            ny (int): 
            nz (int): 
            coord_key (str): 
            zcorn_key (str): 
            actnum_key (str): 
        Returns:
            CornerPointCase
        """
        return self._call_pdm_method_return_value("createGridFromKeyValues", CornerPointCase, name=name, nx=nx, ny=ny, nz=nz, coord_key=coord_key, zcorn_key=zcorn_key, actnum_key=actnum_key)


    def create_reservoir_grid_ensemble(self, file_names: List[str]=[], grouping_mode: GroupingMode=GroupingMode.FMU_FOLDER_MODE) -> ReservoirGridEnsemble:
        """
        Create a reservoir grid ensemble from grid files, one for each realization

        Arguments:
            file_names (List[str]): Grid files (EGRID), one for each realization
            grouping_mode (GroupingMode): One of [FMU_FOLDER_MODE, EVEREST_FOLDER_MODE, None, RESINSIGHTOPM_FOLDER_MODE]
        Returns:
            ReservoirGridEnsemble
        """
        return self._call_pdm_method_return_value("createReservoirGridEnsemble", ReservoirGridEnsemble, file_names=file_names, grouping_mode=grouping_mode)


    def export_snapshots(self, content_type: SnapshotContentType=SnapshotContentType.ALL, export_folder: str="", prefix: str="", width: int=-1, height: int=-1, plot_file_format: SnapshotFileFormat=SnapshotFileFormat.PNG) -> None:
        """
        Export snapshots of all 3D views and/or plots in the project

        Arguments:
            content_type (SnapshotContentType): One of [ALL, VIEWS, PLOTS]
            export_folder (str): Folder to export to. Defaults to the 'snapshots' folder next to the project file.
            prefix (str): Prefix for the generated file names
            width (int): Image width in pixels. Use -1 for the current size.
            height (int): Image height in pixels. Use -1 for the current size.
            plot_file_format (SnapshotFileFormat): One of [PNG, PDF]
        Returns:
            
        """
        self._call_pdm_method_void("exportSnapshots", content_type=content_type, export_folder=export_folder, prefix=prefix, width=width, height=height, plot_file_format=plot_file_format)


    def import_formation_names(self, formation_files: List[str]=[]) -> FormationNames:
        """
        Import formation names from files and return the formation names object

        Arguments:
            formation_files (List[str]): Formation files to import (.lyr, .fmu, ...)
        Returns:
            FormationNames
        """
        return self._call_pdm_method_return_value("importFormationNames", FormationNames, formation_files=formation_files)


    def import_summary_case(self, file_name: str="") -> FileSummaryCase:
        """
        Import Summary Case

        Arguments:
            file_name (str): 
        Returns:
            FileSummaryCase
        """
        return self._call_pdm_method_return_value("importSummaryCase", FileSummaryCase, file_name=file_name)


    def import_summary_ensemble(self, file_names: List[str]=[], ensemble_name: str="") -> SummaryEnsemble:
        """
        Import summary files as one ensemble

        Arguments:
            file_names (List[str]): Summary files (SMSPEC), one for each realization
            ensemble_name (str): Ensemble name. Automatically generated if empty
        Returns:
            SummaryEnsemble
        """
        return self._call_pdm_method_return_value("importSummaryEnsemble", SummaryEnsemble, file_names=file_names, ensemble_name=ensemble_name)


    def link_views(self, views: List[View]=[]) -> None:
        """
        Link the specified 3D views

        Arguments:
            views (List[View]): 
        Returns:
            
        """
        self._call_pdm_method_void("linkViews", views=views)


    def load_case(self, path: str="", grid_only: bool=False) -> Case:
        """
        Load a grid case from file and add it to the project

        Arguments:
            path (str): Path to the grid file (EGRID, GRID, GRDECL or ROFF) or geomechanical case (ODB, INP or PVD)
            grid_only (bool): Load the grid geometry only, without results
        Returns:
            Case
        """
        return self._call_pdm_method_return_value("loadCase", Case, path=path, grid_only=grid_only)


    def run_octave_script(self, path: str="", cases: List[Case]=[]) -> None:
        """
        Run an Octave script once per case. Empty case list means all Eclipse cases.

        Arguments:
            path (str): Path to the Octave script
            cases (List[Case]): Cases to run the script for. Empty means all Eclipse cases.
        Returns:
            
        """
        self._call_pdm_method_void("runOctaveScript", path=path, cases=cases)


    def summary_case(self, case_id: int=-1) -> Optional[FileSummaryCase]:
        """
        Find Summary Case

        Arguments:
            case_id (int): 
        Returns:
            FileSummaryCase
        """
        return self._call_pdm_method_return_optional_value("summaryCase", FileSummaryCase, case_id=case_id)


    def surface_folder(self, folder_name: str="") -> Optional[SurfaceCollection]:
        """
        Get the top surface folder, or one of its direct sub folders by name. Nested sub folders are not searched. Returns None if no direct sub folder has the given name.

        Arguments:
            folder_name (str): Name of a direct sub folder of the top surface folder. Empty returns the top folder.
        Returns:
            SurfaceCollection
        """
        return self._call_pdm_method_return_optional_value("surfaceFolder", SurfaceCollection, folder_name=folder_name)


    def tile_views(self, ) -> None:
        """
        Tile all visible 3D view windows

        Arguments:
            
        Returns:
            
        """
        self._call_pdm_method_void("tileViews")


    def unlink_views(self, views: List[View]=[]) -> None:
        """
        Unlink the specified 3D views

        Arguments:
            views (List[View]): 
        Returns:
            
        """
        self._call_pdm_method_void("unlinkViews", views=views)


    def valve_templates(self, ) -> ValveTemplateCollection:
        """
        Get Valve Template Collection

        Arguments:
            
        Returns:
            ValveTemplateCollection
        """
        return self._call_pdm_method_return_value("valveTemplates", ValveTemplateCollection)


    def well_path_collection(self, ) -> WellPathCollection:
        """
        Get Well Path Collection

        Arguments:
            
        Returns:
            WellPathCollection
        """
        return self._call_pdm_method_return_value("wellPathCollection", WellPathCollection)


class ResampleData(PdmObjectBase):
    """
    Attributes:
        time_steps (List[int]): Time Steps
        values (List[float]): Values
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.time_steps: List[int] = []
        self.values: List[float] = []
        PdmObjectBase.__init__(self, pb2_object, channel)
        if ResampleData.__custom_init__ is not None:
            ResampleData.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class EclipseView(View):
    """
    The Eclipse 3d Reservoir View

    Attributes:
        eclipse_case (Optional[Reservoir]): Eclipse Case
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.eclipse_case: Optional[Reservoir] = None
        View.__init__(self, pb2_object, channel)
        if EclipseView.__custom_init__ is not None:
            EclipseView.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_fault_distance(self, name: str="", faults: List[FaultInView]=[]) -> FaultDistance:
        """
        Create a FAULTDIST cell result for a chosen subset of faults

        Arguments:
            name (str): 
            faults (List[FaultInView]): 
        Returns:
            FaultDistance
        """
        return self._call_pdm_method_return_value("add_fault_distance", FaultDistance, name=name, faults=faults)


    def cell_result(self) -> Optional[CellColors]:
        """Cell Result

        Returns:
             CellColors
        """
        children = self.children("CellResult", CellColors)
        return children[0] if len(children) > 0 else None


    def export_current_property(self, export_file: str="", undefined_value: float=0.000000000000000e+00) -> None:
        """
        Export the cell result currently shown in the view to a GRDECL style text file

        Arguments:
            export_file (str): Full path of the file to write
            undefined_value (float): Value written for undefined cells
        Returns:
            
        """
        self._call_pdm_method_void("exportCurrentProperty", export_file=export_file, undefined_value=undefined_value)


    def export_visible_cells(self, export_file: str="", export_keyword: VisibleCellsExportKeyword=VisibleCellsExportKeyword.FLUXNUM, visible_active_cells_value: int=1, hidden_active_cells_value: int=0, inactive_cells_value: int=0) -> None:
        """
        Export a GRDECL keyword with one value per cell based on cell visibility in the view

        Arguments:
            export_file (str): Full path of the file to write
            export_keyword (VisibleCellsExportKeyword): One of [FLUXNUM, MULTNUM, ACTNUM]
            visible_active_cells_value (int): Value for visible active cells
            hidden_active_cells_value (int): Value for hidden active cells
            inactive_cells_value (int): Value for inactive cells
        Returns:
            
        """
        self._call_pdm_method_void("exportVisibleCells", export_file=export_file, export_keyword=export_keyword, visible_active_cells_value=visible_active_cells_value, hidden_active_cells_value=hidden_active_cells_value, inactive_cells_value=inactive_cells_value)


    def fault_collection(self) -> Optional[FaultInViewCollection]:
        """Faults

        Returns:
             FaultInViewCollection
        """
        children = self.children("FaultCollection", FaultInViewCollection)
        return children[0] if len(children) > 0 else None


    def set_faults_visible(self, visible: bool=True) -> None:
        """
        Show or hide the faults in this view

        Arguments:
            visible (bool): 
        Returns:
            
        """
        self._call_pdm_method_void("set_faults_visible", visible=visible)


    def visible_cells_internal(self, visibility_key: str="", time_step: int=0) -> None:
        """
        Visible Cells Internal

        Arguments:
            visibility_key (str): 
            time_step (int): 
        Returns:
            
        """
        self._call_pdm_method_void("visible_cells_internal", visibility_key=visibility_key, time_step=time_step)


class EclipseResult(PdmObjectBase):
    """
    An eclipse result definition

    Attributes:
        flow_tracer_selection_mode (FlowTracerSelectionMode): One of [FLOW_TR_INJ_AND_PROD, FLOW_TR_PRODUCERS, FLOW_TR_INJECTORS, FLOW_TR_BY_SELECTION]
        phase_selection (PhaseSelection): One of [PHASE_ALL, PHASE_OIL, PHASE_GAS, PHASE_WAT]
        porosity_model_type (PorosityModelType): One of [MATRIX_MODEL, FRACTURE_MODEL]
        result_type (PropertyType): One of [DYNAMIC_NATIVE, STATIC_NATIVE, SOURSIMRL, GENERATED, INPUT_PROPERTY, FORMATION_NAMES, ALLAN_DIAGRAMS, FLOW_DIAGNOSTICS, INJECTION_FLOODING, QUALITY_CONTROL]
        result_variable (str): Variable
        selected_injector_tracers (List[str]): Injector Tracers
        selected_producer_tracers (List[str]): Producer Tracers
        selected_souring_tracers (List[str]): Tracers
        show_only_visible_categories_in_legend (bool): Show Only Visible Categories In Legend
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.flow_tracer_selection_mode: FlowTracerSelectionMode = FlowTracerSelectionMode.FLOW_TR_INJ_AND_PROD
        self.phase_selection: PhaseSelection = PhaseSelection.PHASE_ALL
        self.porosity_model_type: PorosityModelType = PorosityModelType.MATRIX_MODEL
        self.result_type: PropertyType = PropertyType.DYNAMIC_NATIVE
        self.result_variable: str = "None"
        self.selected_injector_tracers: List[str] = []
        self.selected_producer_tracers: List[str] = []
        self.selected_souring_tracers: List[str] = []
        self.show_only_visible_categories_in_legend: bool = True
        PdmObjectBase.__init__(self, pb2_object, channel)
        if EclipseResult.__custom_init__ is not None:
            EclipseResult.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class CellColors(EclipseResult):
    """
    Eclipse Cell Colors class

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        EclipseResult.__init__(self, pb2_object, channel)
        if CellColors.__custom_init__ is not None:
            CellColors.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class CommandRouter(PdmObjectBase):
    """
    The CommandRouter is used to call code independent to the project

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if CommandRouter.__custom_init__ is not None:
            CommandRouter.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def extract_surfaces(self, grid_model_filename: str="", layers: List[int]=[], minimum_i: int=-1, maximum_i: int=-1, minimum_j: int=-1, maximum_j: int=-1) -> None:
        """
        Extract Layer Surface

        Arguments:
            grid_model_filename (str): 
            layers (List[int]): 
            minimum_i (int): 
            maximum_i (int): 
            minimum_j (int): 
            maximum_j (int): 
        Returns:
            
        """
        self._call_pdm_method_void("ExtractSurfaces", grid_model_filename=grid_model_filename, layers=layers, minimum_i=minimum_i, maximum_i=maximum_i, minimum_j=minimum_j, maximum_j=maximum_j)


class EclipseContourMap(EclipseView):
    """
    A contour map for Eclipse cases

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        EclipseView.__init__(self, pb2_object, channel)
        if EclipseContourMap.__custom_init__ is not None:
            EclipseContourMap.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class EclipseCaseEnsemble(NamedObject):
    """
    Grid Ensemble

    Attributes:
        id (int): Id
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.id: int = -1
        NamedObject.__init__(self, pb2_object, channel)
        if EclipseCaseEnsemble.__custom_init__ is not None:
            EclipseCaseEnsemble.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class EnsembleCurveSet(PdmObjectBase):
    """
    A curve set for a summary ensemble

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if EnsembleCurveSet.__custom_init__ is not None:
            EnsembleCurveSet.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class EnsembleCurveSetCollection(PdmObjectBase):
    """
    A collection of ensemble curve sets

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if EnsembleCurveSetCollection.__custom_init__ is not None:
            EnsembleCurveSetCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def ensemble_curve_sets(self) -> List[EnsembleCurveSet]:
        """Ensemble Curve Sets

        Returns:
             List[EnsembleCurveSet]
        """
        return self.children("EnsembleCurveSets", EnsembleCurveSet)


class FaultDistance(PdmObjectBase):
    """
    Per-cell distance to a selected subset of faults

    Attributes:
        result_name (str): Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.result_name: str = ""
        PdmObjectBase.__init__(self, pb2_object, channel)
        if FaultDistance.__custom_init__ is not None:
            FaultDistance.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class FaultDistanceCollection(PdmObjectBase):
    """
    Collection of named, subset-based FAULTDIST results

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if FaultDistanceCollection.__custom_init__ is not None:
            FaultDistanceCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def fault_distances(self) -> List[FaultDistance]:
        """

        Returns:
             List[FaultDistance]
        """
        return self.children("FaultDistances", FaultDistance)


class GenericView(View):
    """
    A 3D view not tied to any grid case

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        View.__init__(self, pb2_object, channel)
        if GenericView.__custom_init__ is not None:
            GenericView.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class GeoMechContourMap(GeoMechView):
    """
    A contour map for GeoMech cases

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        GeoMechView.__init__(self, pb2_object, channel)
        if GeoMechContourMap.__custom_init__ is not None:
            GeoMechContourMap.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class GridCaseGroup(PdmObjectBase):
    """
    A statistics case group

    Attributes:
        group_id (int): Case Group ID
        user_description (str): Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.group_id: int = -1
        self.user_description: str = "Grid Case Group"
        PdmObjectBase.__init__(self, pb2_object, channel)
        if GridCaseGroup.__custom_init__ is not None:
            GridCaseGroup.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def create_statistics_case(self, populate_result_selection: bool=False) -> RimStatisticalCalculation:
        """
        Create a new statistics case in the grid case group

        Arguments:
            populate_result_selection (bool): Select all available source properties for statistics. When false, no properties are selected and set_source_properties() must be called before compute_statistics().
        Returns:
            RimStatisticalCalculation
        """
        return self._call_pdm_method_return_value("create_statistics_case", RimStatisticalCalculation, populate_result_selection=populate_result_selection)


    def replace_source_cases(self, grid_files: List[str]=[], project_file: str="") -> None:
        """
        Replace all source cases of the group with the given grid files and reload the project

        Arguments:
            grid_files (List[str]): Paths to the new grid files
            project_file (str): Optional project file to reload. Defaults to the current project file.
        Returns:
            
        """
        self._call_pdm_method_void("replaceSourceCases", grid_files=grid_files, project_file=project_file)


class MswSettings(PdmObjectBase):
    """
    Multi Segment Well Completion Settings

    Attributes:
        custom_values_for_lateral (bool): Custom Values for Lateral
        enforce_max_segment_length (bool): Enforce Max Segment Length
        length_and_depth (LengthAndDepth): One of [INC, ABS]
        liner_diameter (float): Liner Inner Diameter
        max_segment_length (float): Max Segment Length
        pressure_drop (PressureDrop): One of [H--, HF-, HFA]
        reference_md_type (ReferenceMdType): One of [GridEntryPoint, UserDefined]
        roughness_factor (float): Roughness Factor
        user_defined_reference_md (float): User Defined Reference MD
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.custom_values_for_lateral: bool = False
        self.enforce_max_segment_length: bool = False
        self.length_and_depth: LengthAndDepth = LengthAndDepth.ABS
        self.liner_diameter: float = 1.520000000000000e-01
        self.max_segment_length: float = 2.000000000000000e+02
        self.pressure_drop: PressureDrop = PressureDrop.HF_
        self.reference_md_type: ReferenceMdType = ReferenceMdType.GridEntryPoint
        self.roughness_factor: float = 1.000000000000000e-05
        self.user_defined_reference_md: float = 0.000000000000000e+00
        PdmObjectBase.__init__(self, pb2_object, channel)
        if MswSettings.__custom_init__ is not None:
            MswSettings.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class MudWeightWindowParameters(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if MudWeightWindowParameters.__custom_init__ is not None:
            MudWeightWindowParameters.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class RimPolygonAppearance(PdmObjectBase):
    """
    Attributes:
        is_closed (bool): Closed Polygon
        line_color (str): Line Color
        line_thickness (int): Line Thickness
        lock_polygon (bool): Lock Polygon to Plane
        polygon_plane_depth (float): Polygon Plane Depth
        show_lines (bool): Show Lines
        show_spheres (bool): Show Spheres
        sphere_color (str): Sphere Color
        sphere_radius_factor (float): Sphere Radius Factor
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.is_closed: bool = True
        self.line_color: str = "#ffa500"
        self.line_thickness: int = 3
        self.lock_polygon: bool = False
        self.polygon_plane_depth: float = 0.000000000000000e+00
        self.show_lines: bool = True
        self.show_spheres: bool = False
        self.sphere_color: str = "#ffa500"
        self.sphere_radius_factor: float = 1.500000000000000e-01
        PdmObjectBase.__init__(self, pb2_object, channel)
        if RimPolygonAppearance.__custom_init__ is not None:
            RimPolygonAppearance.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class ReservoirGridEnsemble(NamedObject):
    """
    Grid Ensemble from File Set

    Attributes:
        group_id (int): Ensemble ID
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.group_id: int = -1
        NamedObject.__init__(self, pb2_object, channel)
        if ReservoirGridEnsemble.__custom_init__ is not None:
            ReservoirGridEnsemble.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_well_target_mapping(self, name: str="") -> WellTargetMapping:
        """
        Create a well target mapping with the same defaults as the user interface. Set fields on the returned object, call update() and then compute().

        Arguments:
            name (str): Name of the well target mapping. Automatically generated if empty
        Returns:
            WellTargetMapping
        """
        return self._call_pdm_method_return_value("AddWellTargetMapping", WellTargetMapping, name=name)


    def data_filter_collection(self) -> Optional[DataFilterCollection]:
        """Data Filters

        Returns:
             DataFilterCollection
        """
        children = self.children("DataFilterCollection", DataFilterCollection)
        return children[0] if len(children) > 0 else None


    def formation_names_internal(self, union: bool=False) -> DataContainerString:
        """
        Formation names of the main case, or of all realizations

        Arguments:
            union (bool): Return the union of the formation names of all realizations
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("FormationNamesInternal", DataContainerString, union=union)


    def well_target_mappings(self) -> List[WellTargetMapping]:
        """Well Target Mappings

        Returns:
             List[WellTargetMapping]
        """
        return self.children("WellTargetMappings", WellTargetMapping)


class RimRoffCaseSumo(Reservoir):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        Reservoir.__init__(self, pb2_object, channel)
        if RimRoffCaseSumo.__custom_init__ is not None:
            RimRoffCaseSumo.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class RimStatisticalCalculation(Reservoir):
    """
    Attributes:
        calculate_percentiles (bool): Calculate Percentiles
        dynamic_properties_to_calculate (List[str]): Dyn Prop
        fracture_dynamic_properties_to_calculate (List[str]): 
        fracture_generated_properties_to_calculate (List[str]): 
        fracture_input_properties_to_calculate (List[str]): 
        fracture_static_properties_to_calculate (List[str]): 
        generated_properties_to_calculate (List[str]): 
        high_percentile (float): High
        input_properties_to_calculate (List[str]): 
        low_percentile (float): Low
        mid_percentile (float): Mid
        only_create_selected_time_steps (bool): Only Create Selected Time Steps
        percentile_calculation_type (PercentileCalculationType): One of [NearestObservationPercentile, HistogramEstimatedPercentile, InterpolatedObservationPercentile]
        porosity_model (PorosityModelType): One of [MATRIX_MODEL, FRACTURE_MODEL]
        result_type (PropertyType): One of [DYNAMIC_NATIVE, STATIC_NATIVE, SOURSIMRL, GENERATED, INPUT_PROPERTY, FORMATION_NAMES, ALLAN_DIAGRAMS, FLOW_DIAGNOSTICS, INJECTION_FLOODING, QUALITY_CONTROL]
        selected_time_steps (List[int]): Time Step Selection
        static_properties_to_calculate (List[str]): Stat Prop
        use_zero_as_inactive_cell_value (bool): Use Zero as Inactive Cell Value
        well_data_source_case_ptr (Optional[Reservoir]): Well Data Source Case
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.calculate_percentiles: bool = True
        self.dynamic_properties_to_calculate: List[str] = []
        self.fracture_dynamic_properties_to_calculate: List[str] = []
        self.fracture_generated_properties_to_calculate: List[str] = []
        self.fracture_input_properties_to_calculate: List[str] = []
        self.fracture_static_properties_to_calculate: List[str] = []
        self.generated_properties_to_calculate: List[str] = []
        self.high_percentile: float = 9.000000000000000e+01
        self.input_properties_to_calculate: List[str] = []
        self.low_percentile: float = 1.000000000000000e+01
        self.mid_percentile: float = 5.000000000000000e+01
        self.only_create_selected_time_steps: bool = True
        self.percentile_calculation_type: PercentileCalculationType = PercentileCalculationType.InterpolatedObservationPercentile
        self.porosity_model: PorosityModelType = PorosityModelType.MATRIX_MODEL
        self.result_type: PropertyType = PropertyType.DYNAMIC_NATIVE
        self.selected_time_steps: List[int] = []
        self.static_properties_to_calculate: List[str] = []
        self.use_zero_as_inactive_cell_value: bool = False
        self.well_data_source_case_ptr: Optional[Reservoir] = None
        Reservoir.__init__(self, pb2_object, channel)
        if RimStatisticalCalculation.__custom_init__ is not None:
            RimStatisticalCalculation.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def clear_source_properties(self, ) -> None:
        """
        The Abstract Base Class for the Project Data Model

        Arguments:
            
        Returns:
            
        """
        self._call_pdm_method_void("clear_source_properties")


    def compute_statistics(self, update_views: bool=False) -> None:
        """
        Compute statistics for the selected source properties

        Arguments:
            update_views (bool): Update the 3D views of the case after computing, and create a view if none exists
        Returns:
            
        """
        self._call_pdm_method_void("compute_statistics", update_views=update_views)


    def set_source_properties(self, property_type: str="", property_names: List[str]=[]) -> None:
        """
        

        Arguments:
            property_type (str): 
            property_names (List[str]): 
        Returns:
            
        """
        self._call_pdm_method_void("set_source_properties", property_type=property_type, property_names=property_names)


class WellPathTimeIn(PdmObjectBase):
    """
    A ResInsight Well Tie-in

    Attributes:
        add_valve_at_connection (bool): Add Outlet Valve for Branch
        custom_outlet_valve_md (Tuple[bool, float]): Outlet Valve Custom MD
        tie_in_measured_depth (float): Tie In Measured Depth
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.add_valve_at_connection: bool = False
        self.custom_outlet_valve_md: Tuple[bool, float] = (False, 0.000000000000000e+00)
        self.tie_in_measured_depth: float = 0.000000000000000e+00
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellPathTimeIn.__custom_init__ is not None:
            WellPathTimeIn.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def valve(self) -> Optional[WellPathValve]:
        """Branch Outlet Valve

        Returns:
             WellPathValve
        """
        children = self.children("Valve", WellPathValve)
        return children[0] if len(children) > 0 else None


class WellTargetClusterStatistics(PdmObjectBase):
    """
    Statistics for one cluster found by a well target mapping. Totals are infinite when the case does not have the result.

    Attributes:
        cluster_id (int): Cluster Id. Value of WELL_TARGET_NUM in the cluster cells
        num_cells (int): Number of Cells
        permeability (float): Permeability. Pore volume weighted mean of PERMX
        pressure (float): Pressure. Pore volume weighted mean of PRESSURE
        total_fip_gas (float): Total FIPGAS
        total_fip_oil (float): Total FIPOIL
        total_porv_sgas (float): Total PORV*SGAS
        total_porv_soil (float): Total PORV*SOIL
        total_porv_soil_and_sgas (float): Total PORV*(SOIL+SGAS)
        total_rfip_gas (float): Total RFIPGAS
        total_rfip_oil (float): Total RFIPOIL
        total_sfip_gas (float): Total SFIPGAS
        total_sfip_oil (float): Total SFIPOIL
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.cluster_id: int = -1
        self.num_cells: int = 0
        self.permeability: float = 0.000000000000000e+00
        self.pressure: float = 0.000000000000000e+00
        self.total_fip_gas: float = 0.000000000000000e+00
        self.total_fip_oil: float = 0.000000000000000e+00
        self.total_porv_sgas: float = 0.000000000000000e+00
        self.total_porv_soil: float = 0.000000000000000e+00
        self.total_porv_soil_and_sgas: float = 0.000000000000000e+00
        self.total_rfip_gas: float = 0.000000000000000e+00
        self.total_rfip_oil: float = 0.000000000000000e+00
        self.total_sfip_gas: float = 0.000000000000000e+00
        self.total_sfip_oil: float = 0.000000000000000e+00
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellTargetClusterStatistics.__custom_init__ is not None:
            WellTargetClusterStatistics.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellTargetMapping(NamedObject):
    """
    Finds well target candidates as clusters of cells. Call compute() after changing fields.

    Attributes:
        avoid_faults (bool): Avoid Growing Across Faults
        cell_count_i (int): Cell Count I
        cell_count_j (int): Cell Count J
        cell_count_k (int): Cell Count K
        expand_bounding_box_xy_percent (float): Expand Bounding Box XY [%]
        expand_bounding_box_z_percent (float): Expand Bounding Box Z [%]
        gas_flooding_type (FloodingType): One of [WATER_FLOODING, GAS_FLOODING, USER_DEFINED]
        grow_data_filter (Optional[CellFilter]): Grow Data Filter
        max_iterations (int): Max Iterations
        max_num_targets (int): Maximum Number of Well Targets
        minimum_permeability (float): Permeability [K<sub>h</sub>]. Minimum PERMX for cells in a cluster
        minimum_pressure (float): Pressure. Minimum PRESSURE for cells in a cluster
        minimum_saturation_gas (float): Saturation Gas. Minimum SGAS for cells in a cluster
        minimum_saturation_oil (float): Saturation Oil. Minimum SOIL for cells in a cluster
        minimum_transmissibility (float): Transmissibility. Minimum transmissibility between cells in a cluster
        oil_flooding_type (FloodingType): One of [WATER_FLOODING, GAS_FLOODING, USER_DEFINED]
        start_data_filter (Optional[CellFilter]): Start Data Filter
        time_step (int): Time Step
        user_defined_flooding_gas (float): Residual oil-in-gas saturation used when gas_flooding_type is USER_DEFINED
        user_defined_flooding_oil (float): Residual oil saturation used when oil_flooding_type is USER_DEFINED
        volume_result_type (VolumeResultType): One of [MOBILE, TOTAL]
        volume_type (VolumeType): One of [OIL, GAS, HYDROCARBON]
        volumes_type (VolumesType): One of [RESERVOIR_VOLUMES, SURFACE_VOLUMES_SFIP, SURFACE_VOLUMES_FIP, RESERVOIR_VOLUMES_COMPUTED]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.avoid_faults: bool = False
        self.cell_count_i: int = 100
        self.cell_count_j: int = 100
        self.cell_count_k: int = 10
        self.expand_bounding_box_xy_percent: float = 5.000000000000000e+00
        self.expand_bounding_box_z_percent: float = 1.000000000000000e+01
        self.gas_flooding_type: FloodingType = FloodingType.GAS_FLOODING
        self.grow_data_filter: Optional[CellFilter] = None
        self.max_iterations: int = 100000
        self.max_num_targets: int = 5
        self.minimum_permeability: float = 0.000000000000000e+00
        self.minimum_pressure: float = 0.000000000000000e+00
        self.minimum_saturation_gas: float = 0.000000000000000e+00
        self.minimum_saturation_oil: float = 0.000000000000000e+00
        self.minimum_transmissibility: float = 0.000000000000000e+00
        self.oil_flooding_type: FloodingType = FloodingType.WATER_FLOODING
        self.start_data_filter: Optional[CellFilter] = None
        self.time_step: int = 0
        self.user_defined_flooding_gas: float = 0.000000000000000e+00
        self.user_defined_flooding_oil: float = 0.000000000000000e+00
        self.volume_result_type: VolumeResultType = VolumeResultType.TOTAL
        self.volume_type: VolumeType = VolumeType.OIL
        self.volumes_type: VolumesType = VolumesType.RESERVOIR_VOLUMES_COMPUTED
        NamedObject.__init__(self, pb2_object, channel)
        if WellTargetMapping.__custom_init__ is not None:
            WellTargetMapping.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def cluster_statistics(self) -> List[WellTargetClusterStatistics]:
        """Cluster Statistics. Statistics per cluster from the last computation. Empty for ensembles.

        Returns:
             List[WellTargetClusterStatistics]
        """
        return self.children("ClusterStatistics", WellTargetClusterStatistics)


    def compute(self, ) -> None:
        """
        Compute the well target mapping using the current settings

        Arguments:
            
        Returns:
            
        """
        self._call_pdm_method_void("Compute")


    def ensemble_statistics_case(self) -> Optional[Reservoir]:
        """Ensemble Statistics Case. Statistics grid case created when computing for an ensemble

        Returns:
             Reservoir
        """
        children = self.children("EnsembleStatisticsCase", Reservoir)
        return children[0] if len(children) > 0 else None


class RoffCase(Reservoir):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        Reservoir.__init__(self, pb2_object, channel)
        if RoffCase.__custom_init__ is not None:
            RoffCase.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class SegmentCollection(PdmObjectBase):
    """
    SegmentCollection

    Attributes:
        compsegs_segment_number (CompsegsSegmentNumber): One of [AssignedBySimulator, Exported]
        custom_values_for_lateral (bool): Custom Values for Lateral
        length_and_depth (LengthAndDepth): One of [INC, ABS]
        liner_diameter (float): Liner Inner Diameter
        pressure_drop (PressureDrop): One of [H--, HF-, HFA]
        reference_md_type (ReferenceMdType): One of [GridEntryPoint, UserDefined]
        roughness_factor (float): Roughness Factor
        single_segment_after_last_perforation (bool): Single Segment After Last Perforation
        single_segment_before_first_perforation (bool): Single Segment Before First Perforation
        user_defined_reference_md (float): User Defined Reference MD
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.compsegs_segment_number: CompsegsSegmentNumber = CompsegsSegmentNumber.AssignedBySimulator
        self.custom_values_for_lateral: bool = False
        self.length_and_depth: LengthAndDepth = LengthAndDepth.ABS
        self.liner_diameter: float = 1.520000000000000e-01
        self.pressure_drop: PressureDrop = PressureDrop.HF_
        self.reference_md_type: ReferenceMdType = ReferenceMdType.GridEntryPoint
        self.roughness_factor: float = 1.000000000000000e-05
        self.single_segment_after_last_perforation: bool = False
        self.single_segment_before_first_perforation: bool = False
        self.user_defined_reference_md: float = 0.000000000000000e+00
        PdmObjectBase.__init__(self, pb2_object, channel)
        if SegmentCollection.__custom_init__ is not None:
            SegmentCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_segment_interval(self, start_md: float=0.000000000000000e+00, end_md: float=1.000000000000000e+02, diameter: float=1.520000000000000e-01, roughness_factor: float=1.000000000000000e-05) -> SegmentInterval:
        """
        

        Arguments:
            start_md (float): 
            end_md (float): 
            diameter (float): 
            roughness_factor (float): 
        Returns:
            SegmentInterval
        """
        return self._call_pdm_method_return_value("AddSegmentInterval", SegmentInterval, start_md=start_md, end_md=end_md, diameter=diameter, roughness_factor=roughness_factor)


    def intervals(self) -> List[SegmentInterval]:
        """Segment Intervals

        Returns:
             List[SegmentInterval]
        """
        return self.children("Intervals", SegmentInterval)


class SegmentInterval(PdmObjectBase):
    """
    SegmentInterval

    Attributes:
        diameter (float): Diameter
        end_md (float): End MD
        fixed_segment_length (Tuple[bool, float]): Fixed Segment Length
        max_segment_length (Tuple[bool, float]): Max Segment Length
        min_segment_length (Tuple[bool, float]): Min Segment Length
        roughness_factor (float): Roughness Factor
        start_md (float): Start MD
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.diameter: float = 1.520000000000000e-01
        self.end_md: float = 0.000000000000000e+00
        self.fixed_segment_length: Tuple[bool, float] = (False, 5.000000000000000e+01)
        self.max_segment_length: Tuple[bool, float] = (False, 1.000000000000000e+02)
        self.min_segment_length: Tuple[bool, float] = (False, 1.000000000000000e+01)
        self.roughness_factor: float = 1.000000000000000e-05
        self.start_md: float = 0.000000000000000e+00
        PdmObjectBase.__init__(self, pb2_object, channel)
        if SegmentInterval.__custom_init__ is not None:
            SegmentInterval.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def set_fixed_segment_length(self, length: float=5.000000000000000e+01, enable: bool=True) -> SegmentInterval:
        """
        

        Arguments:
            length (float): 
            enable (bool): 
        Returns:
            SegmentInterval
        """
        return self._call_pdm_method_return_value("SetFixedSegmentLength", SegmentInterval, length=length, enable=enable)


    def set_max_segment_length(self, length: float=5.000000000000000e+01, enable: bool=True) -> SegmentInterval:
        """
        

        Arguments:
            length (float): 
            enable (bool): 
        Returns:
            SegmentInterval
        """
        return self._call_pdm_method_return_value("SetMaxSegmentLength", SegmentInterval, length=length, enable=enable)


    def set_min_segment_length(self, length: float=5.000000000000000e+01, enable: bool=True) -> SegmentInterval:
        """
        

        Arguments:
            length (float): 
            enable (bool): 
        Returns:
            SegmentInterval
        """
        return self._call_pdm_method_return_value("SetMinSegmentLength", SegmentInterval, length=length, enable=enable)


class FractureTemplate(PdmObjectBase):
    """
    Attributes:
        azimuth_angle (float): Azimuth Angle
        beta_factor_type (BetaFactorType): One of [UserDefinedBetaFactor, FractureBetaFactor]
        conductivity_factor (float): Conductivity
        conductivity_type (ConductivityType): One of [InfiniteConductivity, FiniteConductivity, FiniteConductivityInfiniteWellPI]
        d_factor_scale_factor (float): D-factor
        effective_permeability (float): Effective Permeability (Ke) [mD]
        fracture_width (float): Fracture Width (h)
        fracture_width_type (FractureWidthType): One of [UserDefinedWidth, FractureWidth]
        gas_viscosity (float): <html>Gas Viscosity (&mu;)</html> [cP]
        height_scale_factor (float): Height
        id (int): ID
        inertial_coefficient (float): <html>Inertial Coefficient (&beta;)</html> [Forch. unit]
        non_darcy_flow_type (NonDarcyFlowType): One of [None, Computed, UserDefined]
        orientation (Orientation): One of [Azimuth, Longitudinal, Transverse]
        perforation_length (float): Perforation Length
        permeability_type (PermeabilityType): One of [UserDefinedPermeability, FractureConductivity]
        relative_gas_density (float): <html>Relative Gas Density (&gamma;)</html>
        relative_permeability (float): Relative Permeability
        user_defined_d_factor (float): D Factor
        user_defined_perforation_length (bool): User-defined Perforation Length
        user_description (str): Name
        width_scale_factor (float): Half Length
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.azimuth_angle: float = 0
        self.beta_factor_type: BetaFactorType = BetaFactorType.UserDefinedBetaFactor
        self.conductivity_factor: float = 1.000000000000000e+00
        self.conductivity_type: ConductivityType = ConductivityType.FiniteConductivity
        self.d_factor_scale_factor: float = 1.000000000000000e+00
        self.effective_permeability: float = 0.000000000000000e+00
        self.fracture_width: float = 1.000000000000000e-02
        self.fracture_width_type: FractureWidthType = FractureWidthType.FractureWidth
        self.gas_viscosity: float = 2.000000000000000e-02
        self.height_scale_factor: float = 1.000000000000000e+00
        self.id: int = -1
        self.inertial_coefficient: float = 6.083236000000000e-03
        self.non_darcy_flow_type: NonDarcyFlowType = NonDarcyFlowType.None_
        self.orientation: Orientation = Orientation.Transverse
        self.perforation_length: float = 1.000000000000000e+00
        self.permeability_type: PermeabilityType = PermeabilityType.FractureConductivity
        self.relative_gas_density: float = 8.000000000000000e-01
        self.relative_permeability: float = 1.000000000000000e+00
        self.user_defined_d_factor: float = 1.000000000000000e+00
        self.user_defined_perforation_length: bool = False
        self.user_description: str = "Fracture Template"
        self.width_scale_factor: float = 1.000000000000000e+00
        PdmObjectBase.__init__(self, pb2_object, channel)
        if FractureTemplate.__custom_init__ is not None:
            FractureTemplate.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def set_containment(self, top_layer: int=-1, base_layer: int=-1) -> None:
        """
        Set the K layer range fractures from this template are contained within

        Arguments:
            top_layer (int): Zero-based K index of the top layer
            base_layer (int): Zero-based K index of the base layer
        Returns:
            
        """
        self._call_pdm_method_void("setContainment", top_layer=top_layer, base_layer=base_layer)


    def set_scale_factors(self, half_length: float=1.000000000000000e+00, height: float=1.000000000000000e+00, d_factor: float=1.000000000000000e+00, conductivity: float=1.000000000000000e+00) -> None:
        """
        Set Fracture Template Scale Factors.

        Arguments:
            half_length (float): 
            height (float): 
            d_factor (float): 
            conductivity (float): 
        Returns:
            
        """
        self._call_pdm_method_void("SetScaleFactors", half_length=half_length, height=height, d_factor=d_factor, conductivity=conductivity)


class MeshFractureTemplate(FractureTemplate):
    """
    Attributes:
        active_time_step_index (int): Active TimeStep Index
        conductivity_result_name (str): Active Conductivity Result Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.active_time_step_index: int = 0
        self.conductivity_result_name: str = ""
        FractureTemplate.__init__(self, pb2_object, channel)
        if MeshFractureTemplate.__custom_init__ is not None:
            MeshFractureTemplate.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class StimPlanFractureTemplate(MeshFractureTemplate):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        MeshFractureTemplate.__init__(self, pb2_object, channel)
        if StimPlanFractureTemplate.__custom_init__ is not None:
            StimPlanFractureTemplate.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class StimPlanModel(CheckableNamedObject):
    """
    Attributes:
        anchor_position (List[float]): Anchor Position
        auto_compute_barrier (bool): Auto Compute Barrier
        azimuth_angle (float): Azimuth Angle
        barrier (bool): Barrier
        barrier_dip (float): Barrier Dip
        barrier_fault_name (str): Barrier Fault
        barrier_text_annotation (Optional[TextAnnotation]): Barrier Text Annotation
        bounding_box_horizontal (float): Bounding Box Horizontal
        bounding_box_vertical (float): Bounding Box Vertical
        distance_to_barrier (float): Distance To Barrier [m]
        eclipse_case (Optional[Reservoir]): Dynamic Case
        extraction_depth_bottom (float): Depth
        extraction_depth_top (float): Depth
        extraction_offset_bottom (float): Bottom Offset
        extraction_offset_top (float): Top Offset
        extraction_type (ExtractionType): One of [TVT, TST]
        formation_dip (float): Formation Dip
        fracture_orientation (FractureOrientation): One of [Longitudinal, Transverse, Azimuth]
        initial_pressure_eclipse_case (Optional[Reservoir]): Initial Pressure Case
        measured_depth (float): Measured Depth
        original_thickness_direction (List[float]): Original Thickness Direction
        perforation_interval (Optional[Perforation]): Perforation Interval
        perforation_length (float): Perforation Length [m]
        poro_elastic_constant (float): Poro-Elastic Constant
        relative_permeability_factor (float): Relative Permeability Factor
        show_all_faults (bool): Show All Faults
        show_only_barrier_fault (bool): Show Only Barrier Fault
        static_eclipse_case (Optional[Reservoir]): Static Case
        thermal_expansion_coefficient (float): Thermal Expansion Coefficient [1/C]
        thickness_direction (List[float]): Thickness Direction
        thickness_direction_well_path (Optional[ModeledWellPath]): Thickness Direction Well Path
        time_step (int): Time Step
        use_detailed_fluid_loss (bool): Use Detailed Fluid Loss
        well_penetration_layer (int): Well Penetration Layer
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.anchor_position: List[float] = [0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00]
        self.auto_compute_barrier: bool = True
        self.azimuth_angle: float = 0.000000000000000e+00
        self.barrier: bool = True
        self.barrier_dip: float = 0.000000000000000e+00
        self.barrier_fault_name: str = ""
        self.barrier_text_annotation: Optional[TextAnnotation] = None
        self.bounding_box_horizontal: float = 5.000000000000000e+01
        self.bounding_box_vertical: float = 1.000000000000000e+02
        self.distance_to_barrier: float = 0.000000000000000e+00
        self.eclipse_case: Optional[Reservoir] = None
        self.extraction_depth_bottom: float = -1.000000000000000e+00
        self.extraction_depth_top: float = -1.000000000000000e+00
        self.extraction_offset_bottom: float = -1.000000000000000e+00
        self.extraction_offset_top: float = -1.000000000000000e+00
        self.extraction_type: ExtractionType = ExtractionType.TST
        self.formation_dip: float = 0.000000000000000e+00
        self.fracture_orientation: FractureOrientation = FractureOrientation.Longitudinal
        self.initial_pressure_eclipse_case: Optional[Reservoir] = None
        self.measured_depth: float = 0.000000000000000e+00
        self.original_thickness_direction: List[float] = [0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00]
        self.perforation_interval: Optional[Perforation] = None
        self.perforation_length: float = 1.000000000000000e+01
        self.poro_elastic_constant: float = 0.000000000000000e+00
        self.relative_permeability_factor: float = 5.000000000000000e-01
        self.show_all_faults: bool = False
        self.show_only_barrier_fault: bool = False
        self.static_eclipse_case: Optional[Reservoir] = None
        self.thermal_expansion_coefficient: float = 0.000000000000000e+00
        self.thickness_direction: List[float] = [0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00]
        self.thickness_direction_well_path: Optional[ModeledWellPath] = None
        self.time_step: int = 0
        self.use_detailed_fluid_loss: bool = True
        self.well_penetration_layer: int = 2
        CheckableNamedObject.__init__(self, pb2_object, channel)
        if StimPlanModel.__custom_init__ is not None:
            StimPlanModel.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def export_to_file(self, directory_path: str="") -> None:
        """
        Export StimPlan Model Plot to File

        Arguments:
            directory_path (str): Directory Path
        Returns:
            
        """
        self._call_pdm_method_void("ExportToFile", directory_path=directory_path)


class StimPlanModelCollection(CheckableNamedObject):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        CheckableNamedObject.__init__(self, pb2_object, channel)
        if StimPlanModelCollection.__custom_init__ is not None:
            StimPlanModelCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def append_stim_plan_model(self, well_path: Optional[WellPath]=None, measured_depth: float=0.000000000000000e+00, stim_plan_model_template: Optional[StimPlanModelTemplate]=None) -> StimPlanModel:
        """
        Create a new StimPlan Model

        Arguments:
            well_path (Optional[WellPath]): Well Path
            measured_depth (float): 
            stim_plan_model_template (Optional[StimPlanModelTemplate]): StimPlan Model Template
        Returns:
            StimPlanModel
        """
        return self._call_pdm_method_return_value("AppendStimPlanModel", StimPlanModel, well_path=well_path, measured_depth=measured_depth, stim_plan_model_template=stim_plan_model_template)


    def stim_plan_models(self) -> List[StimPlanModel]:
        """

        Returns:
             List[StimPlanModel]
        """
        return self.children("StimPlanModels", StimPlanModel)


class DepthTrackPlot(PlotWindow):
    """
    Attributes:
        auto_scale_depth_enabled (bool): Auto Scale
        auto_zoom_max_depth_factor (float): Auto Zoom Maximum Factor
        auto_zoom_min_depth_factor (float): Auto Zoom Minimum Factor
        axis_title_font_size (SubTitleFontSize): One of [XX_Small, X_Small, Small, Medium, Large, X_Large, XX_Large]
        axis_value_font_size (SubTitleFontSize): One of [XX_Small, X_Small, Small, Medium, Large, X_Large, XX_Large]
        depth_type (DepthType): One of [MEASURED_DEPTH, TRUE_VERTICAL_DEPTH, PSEUDO_LENGTH, CONNECTION_NUMBER, TRUE_VERTICAL_DEPTH_RKB]
        depth_unit (DepthUnit): One of [UNIT_METER, UNIT_FEET, UNIT_NONE]
        maximum_depth (float): Max
        minimum_depth (float): Min
        show_depth_grid_lines (ShowDepthGridLines): One of [GRID_X_NONE, GRID_X_MAJOR, GRID_X_MAJOR_AND_MINOR]
        show_depth_marker_line (bool): Show Depth Marker Line
        sub_title_font_size (SubTitleFontSize): One of [XX_Small, X_Small, Small, Medium, Large, X_Large, XX_Large]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.auto_scale_depth_enabled: bool = True
        self.auto_zoom_max_depth_factor: float = 0.000000000000000e+00
        self.auto_zoom_min_depth_factor: float = 0.000000000000000e+00
        self.axis_title_font_size: SubTitleFontSize = SubTitleFontSize.Medium
        self.axis_value_font_size: SubTitleFontSize = SubTitleFontSize.Medium
        self.depth_type: DepthType = DepthType.MEASURED_DEPTH
        self.depth_unit: DepthUnit = DepthUnit.UNIT_METER
        self.maximum_depth: float = 1.000000000000000e+03
        self.minimum_depth: float = 0.000000000000000e+00
        self.show_depth_grid_lines: ShowDepthGridLines = ShowDepthGridLines.GRID_X_MAJOR
        self.show_depth_marker_line: bool = False
        self.sub_title_font_size: SubTitleFontSize = SubTitleFontSize.Medium
        PlotWindow.__init__(self, pb2_object, channel)
        if DepthTrackPlot.__custom_init__ is not None:
            DepthTrackPlot.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class StimPlanModelPlot(DepthTrackPlot):
    """
    A fracture model plot

    Attributes:
        eclipse_case (Optional[Reservoir]): Case
        stim_plan_model (Optional[StimPlanModel]): StimPlan Model
        time_step (int): Time Step
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.eclipse_case: Optional[Reservoir] = None
        self.stim_plan_model: Optional[StimPlanModel] = None
        self.time_step: int = 0
        DepthTrackPlot.__init__(self, pb2_object, channel)
        if StimPlanModelPlot.__custom_init__ is not None:
            StimPlanModelPlot.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class StimPlanModelPlotCollection(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if StimPlanModelPlotCollection.__custom_init__ is not None:
            StimPlanModelPlotCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def append_stim_plan_model_plot(self, stim_plan_model: Optional[StimPlanModel]=None) -> StimPlanModelPlot:
        """
        Create a new StimPlan Model

        Arguments:
            stim_plan_model (Optional[StimPlanModel]): StimPlan Model
        Returns:
            StimPlanModelPlot
        """
        return self._call_pdm_method_return_value("AppendStimPlanModelPlot", StimPlanModelPlot, stim_plan_model=stim_plan_model)


    def stim_plan_model_plots(self) -> List[StimPlanModelPlot]:
        """

        Returns:
             List[StimPlanModelPlot]
        """
        return self.children("StimPlanModelPlots", StimPlanModelPlot)


class StimPlanModelTemplate(NamedObject):
    """
    Attributes:
        default_facies (str): Default Facies
        default_permeability (float): Default Permeability
        default_porosity (float): Default Porosity
        dynamic_eclipse_case (Optional[Reservoir]): Dynamic Case
        id (int): ID
        initial_pressure_eclipse_case (Optional[Reservoir]): Initial Pressure Case
        overburden_facies (str): Overburden Facies
        overburden_fluid_density (float): Overburden Fluid Density [g/cm^3]
        overburden_formation (str): Overburden Formation
        overburden_height (float): Overburden Height
        overburden_permeability (float): Overburden Permeability
        overburden_porosity (float): Overburden Porosity
        reference_temperature (float): Temperature [C]
        reference_temperature_depth (float): Temperature Depth [m]
        reference_temperature_gradient (float): Temperature Gradient [C/m]
        static_eclipse_case (Optional[Reservoir]): Static Case
        stress_depth (float): Stress Depth
        time_step (int): Time Step
        underburden_facies (str): Underburden Facies
        underburden_fluid_density (float): Underburden Fluid Density [g/cm^3]
        underburden_formation (str): Underburden Formation
        underburden_height (float): Underburden Height
        underburden_permeability (float): Underburden Permeability
        underburden_porosity (float): Underburden Porosity
        use_eql_num_for_pressure_interpolation (bool): Use EQLNUM For Pressure Interpolation
        use_pressure_table_for_initial_pressure (bool): Use Pressure Table For Initial Pressure
        use_pressure_table_for_pressure (bool): Use Pressure Table For Pressure
        vertical_stress (float): Vertical Stress
        vertical_stress_gradient (float): Vertical Stress Gradient
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.default_facies: str = ""
        self.default_permeability: float = 1.000000000000000e-04
        self.default_porosity: float = 1.000000000000000e-02
        self.dynamic_eclipse_case: Optional[Reservoir] = None
        self.id: int = -1
        self.initial_pressure_eclipse_case: Optional[Reservoir] = None
        self.overburden_facies: str = ""
        self.overburden_fluid_density: float = 1.030000000000000e+00
        self.overburden_formation: str = ""
        self.overburden_height: float = 5.000000000000000e+01
        self.overburden_permeability: float = 1.000000000000000e-05
        self.overburden_porosity: float = 0.000000000000000e+00
        self.reference_temperature: float = 7.000000000000000e+01
        self.reference_temperature_depth: float = 2.500000000000000e+03
        self.reference_temperature_gradient: float = 2.500000000000000e-02
        self.static_eclipse_case: Optional[Reservoir] = None
        self.stress_depth: float = 1.000000000000000e+03
        self.time_step: int = 0
        self.underburden_facies: str = ""
        self.underburden_fluid_density: float = 1.030000000000000e+00
        self.underburden_formation: str = ""
        self.underburden_height: float = 5.000000000000000e+01
        self.underburden_permeability: float = 1.000000000000000e-05
        self.underburden_porosity: float = 0.000000000000000e+00
        self.use_eql_num_for_pressure_interpolation: bool = True
        self.use_pressure_table_for_initial_pressure: bool = False
        self.use_pressure_table_for_pressure: bool = False
        self.vertical_stress: float = 2.380000000000000e+02
        self.vertical_stress_gradient: float = 2.380000000000000e-01
        NamedObject.__init__(self, pb2_object, channel)
        if StimPlanModelTemplate.__custom_init__ is not None:
            StimPlanModelTemplate.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def elastic_properties(self) -> Optional[ElasticProperties]:
        """Elastic Properties

        Returns:
             ElasticProperties
        """
        children = self.children("ElasticProperties", ElasticProperties)
        return children[0] if len(children) > 0 else None


    def facies_initial_pressure_configs(self) -> List[FaciesInitialPressureConfig]:
        """Facies Initial Pressure Configs

        Returns:
             List[FaciesInitialPressureConfig]
        """
        return self.children("FaciesInitialPressureConfigs", FaciesInitialPressureConfig)


    def facies_properties(self) -> Optional[FaciesProperties]:
        """Facies Properties

        Returns:
             FaciesProperties
        """
        children = self.children("FaciesProperties", FaciesProperties)
        return children[0] if len(children) > 0 else None


    def non_net_layers(self) -> Optional[NonNetLayers]:
        """Non-Net Layers

        Returns:
             NonNetLayers
        """
        children = self.children("NonNetLayers", NonNetLayers)
        return children[0] if len(children) > 0 else None


    def pressure_table(self) -> Optional[PressureTable]:
        """Pressure Table

        Returns:
             PressureTable
        """
        children = self.children("PressureTable", PressureTable)
        return children[0] if len(children) > 0 else None


class StimPlanModelTemplateCollection(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if StimPlanModelTemplateCollection.__custom_init__ is not None:
            StimPlanModelTemplateCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def append_stim_plan_model_template(self, eclipse_case: Optional[Reservoir]=None, time_step: int=0, facies_properties_file_path: str="", elastic_properties_file_path: str="") -> StimPlanModelTemplate:
        """
        Create a new StimPlan Model Template

        Arguments:
            eclipse_case (Optional[Reservoir]): Eclipse Case
            time_step (int): Time Step
            facies_properties_file_path (str): Facies Properties File Path
            elastic_properties_file_path (str): Elastic Properties File Path
        Returns:
            StimPlanModelTemplate
        """
        return self._call_pdm_method_return_value("AppendStimPlanModelTemplate", StimPlanModelTemplate, eclipse_case=eclipse_case, time_step=time_step, facies_properties_file_path=facies_properties_file_path, elastic_properties_file_path=elastic_properties_file_path)


    def stim_plan_model_templates(self) -> List[StimPlanModelTemplate]:
        """StimPlan Model Templates

        Returns:
             List[StimPlanModelTemplate]
        """
        return self.children("StimPlanModelTemplates", StimPlanModelTemplate)


class SummaryEnsemble(PdmObjectBase):
    """
    A group of summary cases, typically an ensemble

    Attributes:
        create_auto_name (bool): Auto Name
        id (int): Ensemble ID
        include_in_auto_reload (bool): Include in Automatic Case Reloads
        is_ensemble (bool): Is Ensemble
        name_count (str): Name
        summary_collection_name (str): Name
        use_key1 (bool): Use First Path Part
        use_key2 (bool): Use Second Path Part
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.create_auto_name: bool = True
        self.id: int = -1
        self.include_in_auto_reload: bool = False
        self.is_ensemble: bool = False
        self.name_count: str = "Group"
        self.summary_collection_name: str = "Group"
        self.use_key1: bool = False
        self.use_key2: bool = False
        PdmObjectBase.__init__(self, pb2_object, channel)
        if SummaryEnsemble.__custom_init__ is not None:
            SummaryEnsemble.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def summary_cases(self) -> List[SummaryCase]:
        """

        Returns:
             List[SummaryCase]
        """
        return self.children("SummaryCases", SummaryCase)


class SummaryCaseSumo(SummaryCase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        SummaryCase.__init__(self, pb2_object, channel)
        if SummaryCaseSumo.__custom_init__ is not None:
            SummaryCaseSumo.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class SummaryPlot(Plot):
    """
    A Summary Plot

    Attributes:
        is_using_auto_name (bool): Auto Title
        normalize_curve_y_values (bool): Normalize all curves
        notes (str): Notes
        plot_description (str): Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.is_using_auto_name: bool = True
        self.normalize_curve_y_values: bool = False
        self.notes: str = ""
        self.plot_description: str = "Summary Plot"
        Plot.__init__(self, pb2_object, channel)
        if SummaryPlot.__custom_init__ is not None:
            SummaryPlot.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def ensemble_curve_set_collection(self) -> Optional[EnsembleCurveSetCollection]:
        """

        Returns:
             EnsembleCurveSetCollection
        """
        children = self.children("EnsembleCurveSetCollection", EnsembleCurveSetCollection)
        return children[0] if len(children) > 0 else None


class SummaryPlotCollection(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if SummaryPlotCollection.__custom_init__ is not None:
            SummaryPlotCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def new_summary_multi_plot(self, summary_cases: List[SummaryCase]=[], ensembles: List[SummaryEnsemble]=[], addresses: List[str]=[]) -> MultiSummaryPlot:
        """
        Create a new multi plot with one subplot for each address

        Arguments:
            summary_cases (List[SummaryCase]): Summary Cases
            ensembles (List[SummaryEnsemble]): Ensembles plotted together in each subplot
            addresses (List[str]): One formatted address string for each subplot
        Returns:
            MultiSummaryPlot
        """
        return self._call_pdm_method_return_value("NewSummaryMultiPlot", MultiSummaryPlot, summary_cases=summary_cases, ensembles=ensembles, addresses=addresses)


    def new_summary_plot(self, summary_cases: List[SummaryCase]=[], ensemble: Optional[SummaryEnsemble]=None, ensembles: List[SummaryEnsemble]=[], address: str="") -> SummaryPlot:
        """
        Create a new Summary Plot

        Arguments:
            summary_cases (List[SummaryCase]): Summary Cases
            ensemble (Optional[SummaryEnsemble]): Ensemble
            ensembles (List[SummaryEnsemble]): Ensembles plotted together in the same plot
            address (str): Formatted address string specifying the plot options
        Returns:
            SummaryPlot
        """
        return self._call_pdm_method_return_value("NewSummaryPlot", SummaryPlot, summary_cases=summary_cases, ensemble=ensemble, ensembles=ensembles, address=address)


class Surface(SurfaceInterface):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        SurfaceInterface.__init__(self, pb2_object, channel)
        if Surface.__custom_init__ is not None:
            Surface.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class TextAnnotation(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if TextAnnotation.__custom_init__ is not None:
            TextAnnotation.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class ThermalFractureTemplate(MeshFractureTemplate):
    """
    Attributes:
        filter_cake_pressure_drop (FilterCakePressureDrop): One of [None, Relative, Absolute]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.filter_cake_pressure_drop: FilterCakePressureDrop = FilterCakePressureDrop.Relative
        MeshFractureTemplate.__init__(self, pb2_object, channel)
        if ThermalFractureTemplate.__custom_init__ is not None:
            ThermalFractureTemplate.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def export_to_file(self, file_path: str="", time_step: int=0) -> None:
        """
        Export Thermal Fracture Template to File

        Arguments:
            file_path (str): File Path
            time_step (int): 
        Returns:
            
        """
        self._call_pdm_method_void("ExportToFile", file_path=file_path, time_step=time_step)


    def time_steps(self, ) -> DataContainerString:
        """
        Get Thermal Fracture Template Time Steps

        Arguments:
            
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("TimeSteps", DataContainerString)


class TriangleGeometry(PdmObjectBase):
    """
    Attributes:
        connections (List[int]): Indices to triangle vertices
        display_model_offset (List[float]): Display Model Offset
        fault_mesh_x_coords (List[float]): Fault Mesh X coords
        fault_mesh_y_coords (List[float]): Fault Mesh Y coords
        fault_mesh_z_coords (List[float]): Fault Mesh Z coords
        mesh_x_coords (List[float]): Mesh X coords
        mesh_y_coords (List[float]): Mesh Y coords
        mesh_z_coords (List[float]): Mesh Z coords
        x_coords (List[float]): X coords
        y_coords (List[float]): Y coords
        z_coords (List[float]): Z coords
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.connections: List[int] = []
        self.display_model_offset: List[float] = [0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00]
        self.fault_mesh_x_coords: List[float] = []
        self.fault_mesh_y_coords: List[float] = []
        self.fault_mesh_z_coords: List[float] = []
        self.mesh_x_coords: List[float] = []
        self.mesh_y_coords: List[float] = []
        self.mesh_z_coords: List[float] = []
        self.x_coords: List[float] = []
        self.y_coords: List[float] = []
        self.z_coords: List[float] = []
        PdmObjectBase.__init__(self, pb2_object, channel)
        if TriangleGeometry.__custom_init__ is not None:
            TriangleGeometry.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class TriangulatedSurface(SurfaceInterface):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        SurfaceInterface.__init__(self, pb2_object, channel)
        if TriangulatedSurface.__custom_init__ is not None:
            TriangulatedSurface.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def get_geometry_to_keys(self, vertices_key: str="", triangles_key: str="") -> None:
        """
        Get geometry to keys.

        Arguments:
            vertices_key (str): Key for x, y and depth of each vertex (float64)
            triangles_key (str): Key for three vertex indices per triangle (uint32)
        Returns:
            
        """
        self._call_pdm_method_void("GetGeometryToKeys", vertices_key=vertices_key, triangles_key=triangles_key)


    def get_property_to_key(self, name: str="", value_key: str="") -> None:
        """
        Get property to key.

        Arguments:
            name (str): Name
            value_key (str): Key Value
        Returns:
            
        """
        self._call_pdm_method_void("GetPropertyToKey", name=name, value_key=value_key)


    def property_names(self, ) -> DataContainerString:
        """
        Property Names.

        Arguments:
            
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("PropertyNames", DataContainerString)


    def set_geometry_from_keys(self, vertices_key: str="", triangles_key: str="") -> None:
        """
        Set geometry from keys.

        Arguments:
            vertices_key (str): Key for x, y and depth of each vertex (float64)
            triangles_key (str): Key for three vertex indices per triangle (uint32)
        Returns:
            
        """
        self._call_pdm_method_void("SetGeometryFromKeys", vertices_key=vertices_key, triangles_key=triangles_key)


    def set_property_from_key(self, name: str="", value_key: str="") -> None:
        """
        Set property from key.

        Arguments:
            name (str): Name
            value_key (str): Key Value
        Returns:
            
        """
        self._call_pdm_method_void("SetPropertyFromKey", name=name, value_key=value_key)


class ValveCollection(CheckableNamedObject):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        CheckableNamedObject.__init__(self, pb2_object, channel)
        if ValveCollection.__custom_init__ is not None:
            ValveCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def valves(self) -> List[WellPathValve]:
        """Valves

        Returns:
             List[WellPathValve]
        """
        return self.children("Valves", WellPathValve)


class ValveTemplate(NamedObject):
    """
    Attributes:
        flow_coefficient (float): Flow Coefficient
        orifice_diameter (float): Orifice Diameter [mm]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.flow_coefficient: float = 7.000000000000000e-01
        self.orifice_diameter: float = 8.000000000000000e+00
        NamedObject.__init__(self, pb2_object, channel)
        if ValveTemplate.__custom_init__ is not None:
            ValveTemplate.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def aicd_parameters(self) -> Optional[WellPathAicdParameters]:
        """AICD Parameters

        Returns:
             WellPathAicdParameters
        """
        children = self.children("AicdParameters", WellPathAicdParameters)
        return children[0] if len(children) > 0 else None


    def sicd_parameters(self) -> Optional[WellPathSicdParameters]:
        """SICD Parameters

        Returns:
             WellPathSicdParameters
        """
        children = self.children("SicdParameters", WellPathSicdParameters)
        return children[0] if len(children) > 0 else None


class ValveTemplateCollection(PdmObjectBase):
    """
    Attributes:
        valve_units (ValveUnits): One of [UNITS_METRIC, UNITS_FIELD, UNITS_UNKNOWN]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.valve_units: ValveUnits = ValveUnits.UNITS_METRIC
        PdmObjectBase.__init__(self, pb2_object, channel)
        if ValveTemplateCollection.__custom_init__ is not None:
            ValveTemplateCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_template(self, completion_type: CompletionType=CompletionType.UNDEFINED, orifice_diameter: float=8.000000000000000e+00, flow_coefficient: float=7.000000000000000e-01, user_label: str="") -> ValveTemplate:
        """
        Add a new valve template

        Arguments:
            completion_type (CompletionType): One of [ICD, ICV, AICD, SICD, UNDEFINED]
            orifice_diameter (float): Orifice diameter
            flow_coefficient (float): Flow coefficient
            user_label (str): User-defined label for the template
        Returns:
            ValveTemplate
        """
        return self._call_pdm_method_return_value("AddTemplate", ValveTemplate, completion_type=completion_type, orifice_diameter=orifice_diameter, flow_coefficient=flow_coefficient, user_label=user_label)


    def valve_definitions(self) -> List[ValveTemplate]:
        """

        Returns:
             List[ValveTemplate]
        """
        return self.children("ValveDefinitions", ValveTemplate)


class WbsParameters(PdmObjectBase):
    """
    Attributes:
        df_source (PorePressureReservoirSource): One of [GRID, LAS_FILE, ELEMENT_PROPERTY_TABLE, USER_DEFINED, HYDROSTATIC, DERIVED_FROM_K0FG, PROPORTIONAL_TO_SH, UNDEFINED]
        fg_multiplier (float): SH Multiplier for FG in Shale
        fg_shale_source (PorePressureReservoirSource): One of [GRID, LAS_FILE, ELEMENT_PROPERTY_TABLE, USER_DEFINED, HYDROSTATIC, DERIVED_FROM_K0FG, PROPORTIONAL_TO_SH, UNDEFINED]
        kfg_source (PorePressureReservoirSource): One of [GRID, LAS_FILE, ELEMENT_PROPERTY_TABLE, USER_DEFINED, HYDROSTATIC, DERIVED_FROM_K0FG, PROPORTIONAL_TO_SH, UNDEFINED]
        ksh_source (PorePressureReservoirSource): One of [GRID, LAS_FILE, ELEMENT_PROPERTY_TABLE, USER_DEFINED, HYDROSTATIC, DERIVED_FROM_K0FG, PROPORTIONAL_TO_SH, UNDEFINED]
        obg_source (PorePressureReservoirSource): One of [GRID, LAS_FILE, ELEMENT_PROPERTY_TABLE, USER_DEFINED, HYDROSTATIC, DERIVED_FROM_K0FG, PROPORTIONAL_TO_SH, UNDEFINED]
        poission_ratio_source (PorePressureReservoirSource): One of [GRID, LAS_FILE, ELEMENT_PROPERTY_TABLE, USER_DEFINED, HYDROSTATIC, DERIVED_FROM_K0FG, PROPORTIONAL_TO_SH, UNDEFINED]
        pore_pressure_non_reservoir_source (PorePressureReservoirSource): One of [GRID, LAS_FILE, ELEMENT_PROPERTY_TABLE, USER_DEFINED, HYDROSTATIC, DERIVED_FROM_K0FG, PROPORTIONAL_TO_SH, UNDEFINED]
        pore_pressure_reservoir_source (PorePressureReservoirSource): One of [GRID, LAS_FILE, ELEMENT_PROPERTY_TABLE, USER_DEFINED, HYDROSTATIC, DERIVED_FROM_K0FG, PROPORTIONAL_TO_SH, UNDEFINED]
        ucs_source (PorePressureReservoirSource): One of [GRID, LAS_FILE, ELEMENT_PROPERTY_TABLE, USER_DEFINED, HYDROSTATIC, DERIVED_FROM_K0FG, PROPORTIONAL_TO_SH, UNDEFINED]
        user_df (float): User Defined DF
        user_kfg (float): User Defined K0_FG
        user_ksh (float): User Defined K0_SH
        user_poisson_ratio (float): User Defined Poisson Ratio
        user_pp_non_reservoir (float):   Multiplier of hydrostatic PP
        user_ucs (float): User Defined UCS [bar]
        water_density (float): Density of Sea Water [g/cm^3]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.df_source: PorePressureReservoirSource = PorePressureReservoirSource.LAS_FILE
        self.fg_multiplier: float = 1.050000000000000e+00
        self.fg_shale_source: PorePressureReservoirSource = PorePressureReservoirSource.DERIVED_FROM_K0FG
        self.kfg_source: PorePressureReservoirSource = PorePressureReservoirSource.LAS_FILE
        self.ksh_source: PorePressureReservoirSource = PorePressureReservoirSource.LAS_FILE
        self.obg_source: PorePressureReservoirSource = PorePressureReservoirSource.GRID
        self.poission_ratio_source: PorePressureReservoirSource = PorePressureReservoirSource.LAS_FILE
        self.pore_pressure_non_reservoir_source: PorePressureReservoirSource = PorePressureReservoirSource.LAS_FILE
        self.pore_pressure_reservoir_source: PorePressureReservoirSource = PorePressureReservoirSource.GRID
        self.ucs_source: PorePressureReservoirSource = PorePressureReservoirSource.LAS_FILE
        self.user_df: float = 7.000000000000000e-01
        self.user_kfg: float = 7.500000000000000e-01
        self.user_ksh: float = 6.500000000000000e-01
        self.user_poisson_ratio: float = 3.500000000000000e-01
        self.user_pp_non_reservoir: float = 1.000000000000000e+00
        self.user_ucs: float = 1.000000000000000e+02
        self.water_density: float = 1.030000000000000e+00
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WbsParameters.__custom_init__ is not None:
            WbsParameters.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class SimulationWell(PdmObjectBase):
    """
    An Eclipse Simulation Well

    Attributes:
        name (str): Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.name: str = ""
        PdmObjectBase.__init__(self, pb2_object, channel)
        if SimulationWell.__custom_init__ is not None:
            SimulationWell.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellLogPlot(DepthTrackPlot):
    """
    A Well Log Plot With a shared Depth Axis and Multiple Tracks

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        DepthTrackPlot.__init__(self, pb2_object, channel)
        if WellLogPlot.__custom_init__ is not None:
            WellLogPlot.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def export_data_as_ascii(self, export_folder: str="", file_prefix: str="", capitalize_file_names: bool=False) -> DataContainerString:
        """
        Export the curves of the plot to a single ASCII file and return the file name

        Arguments:
            export_folder (str): Folder to write the file to. Must exist.
            file_prefix (str): Prefix for the generated file name
            capitalize_file_names (bool): Make the file name upper case
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("exportDataAsAscii", DataContainerString, export_folder=export_folder, file_prefix=file_prefix, capitalize_file_names=capitalize_file_names)


    def export_data_as_las(self, export_folder: str="", file_prefix: str="", export_tvd_rkb: bool=False, capitalize_file_names: bool=False, resample_interval: float=0.000000000000000e+00, convert_to_standard_units: bool=False) -> DataContainerString:
        """
        Export the curves of the plot to LAS files and return the exported file names

        Arguments:
            export_folder (str): Folder to write the LAS files to. Must exist.
            file_prefix (str): Prefix for the generated file names
            export_tvd_rkb (bool): Export in TVD-RKB format
            capitalize_file_names (bool): Make all file names upper case
            resample_interval (float): If > 0.0 the curves are resampled with this interval
            convert_to_standard_units (bool): Convert curve units to standard units
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("exportDataAsLas", DataContainerString, export_folder=export_folder, file_prefix=file_prefix, export_tvd_rkb=export_tvd_rkb, capitalize_file_names=capitalize_file_names, resample_interval=resample_interval, convert_to_standard_units=convert_to_standard_units)


    def new_well_log_track(self, title: str="", case: Optional[Reservoir]=None, well_path: Optional[WellPath]=None) -> WellLogPlotTrack:
        """
        Create a new well log track

        Arguments:
            title (str): Title
            case (Optional[Reservoir]): Case
            well_path (Optional[WellPath]): Well Path
        Returns:
            WellLogPlotTrack
        """
        return self._call_pdm_method_return_value("NewWellLogTrack", WellLogPlotTrack, title=title, case=case, well_path=well_path)


class WellBoreStabilityPlot(WellLogPlot):
    """
    A GeoMechanical Well Bore Stability Plot

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        WellLogPlot.__init__(self, pb2_object, channel)
        if WellBoreStabilityPlot.__custom_init__ is not None:
            WellBoreStabilityPlot.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def parameters(self) -> Optional[WbsParameters]:
        """Well Bore Stability Parameters

        Returns:
             WbsParameters
        """
        children = self.children("Parameters", WbsParameters)
        return children[0] if len(children) > 0 else None


class WellEventControl(WellEvent):
    """
    WellEventControl

    Attributes:
        bhp_limit (float): BHP Limit [bar]
        control_mode (ControlMode): One of [ORAT, WRAT, GRAT, LRAT, RESV, BHP, THP]
        control_value (float): Control Value
        gas_rate (float): Gas Rate [Sm3/day]
        is_producer (bool): Is Producer
        liquid_rate (float): Liquid Rate [Sm3/day]
        oil_rate (float): Oil Rate [Sm3/day]
        thp_limit (float): THP Limit [bar]
        water_rate (float): Water Rate [Sm3/day]
        well_status (WellStatus): One of [OPEN, SHUT, STOP]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.bhp_limit: float = 0.000000000000000e+00
        self.control_mode: ControlMode = ControlMode.ORAT
        self.control_value: float = 0.000000000000000e+00
        self.gas_rate: float = 0.000000000000000e+00
        self.is_producer: bool = True
        self.liquid_rate: float = 0.000000000000000e+00
        self.oil_rate: float = 0.000000000000000e+00
        self.thp_limit: float = 0.000000000000000e+00
        self.water_rate: float = 0.000000000000000e+00
        self.well_status: WellStatus = WellStatus.OPEN
        WellEvent.__init__(self, pb2_object, channel)
        if WellEventControl.__custom_init__ is not None:
            WellEventControl.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellEventKeyword(WellEvent):
    """
    WellEventKeyword

    Attributes:
        keyword_name (str): Keyword Name
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.keyword_name: str = ""
        WellEvent.__init__(self, pb2_object, channel)
        if WellEventKeyword.__custom_init__ is not None:
            WellEventKeyword.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellEventPerf(WellEvent):
    """
    WellEventPerf

    Attributes:
        completion_number (int): Completion Number
        diameter (float): Diameter
        end_md (float): End MD
        skin_factor (float): Skin Factor
        start_md (float): Start MD
        state (State): One of [OPEN, SHUT]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.completion_number: int = 0
        self.diameter: float = 2.160000000000000e-01
        self.end_md: float = 0.000000000000000e+00
        self.skin_factor: float = 0.000000000000000e+00
        self.start_md: float = 0.000000000000000e+00
        self.state: State = State.OPEN
        WellEvent.__init__(self, pb2_object, channel)
        if WellEventPerf.__custom_init__ is not None:
            WellEventPerf.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_filter(self, filter: Optional[CellFilter]=None) -> None:
        """
        Set the cell filter associated with this perforation event (replaces any existing filter)

        Arguments:
            filter (Optional[CellFilter]): Cell Filter
        Returns:
            
        """
        self._call_pdm_method_void("AddFilter", filter=filter)


    def cell_filter(self, ) -> Optional[CellFilter]:
        """
        Cell filter associated with this perforation event, or null if none

        Arguments:
            
        Returns:
            CellFilter
        """
        return self._call_pdm_method_return_optional_value("cell_filter", CellFilter)


class WellEventSegment(WellEvent):
    """
    WellEventSegment

    Attributes:
        end_md (float): End MD
        fixed_segment_length (Tuple[bool, float]): Fixed Segment Length
        inner_diameter (float): Inner Diameter [m]
        max_segment_length (Tuple[bool, float]): Max Segment Length
        min_segment_length (Tuple[bool, float]): Min Segment Length
        roughness (float): Roughness [m]
        start_md (float): Start MD
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.end_md: float = 0.000000000000000e+00
        self.fixed_segment_length: Tuple[bool, float] = (False, 5.000000000000000e+01)
        self.inner_diameter: float = 1.500000000000000e-01
        self.max_segment_length: Tuple[bool, float] = (False, 1.000000000000000e+02)
        self.min_segment_length: Tuple[bool, float] = (False, 1.000000000000000e+01)
        self.roughness: float = 1.000000000000000e-05
        self.start_md: float = 0.000000000000000e+00
        WellEvent.__init__(self, pb2_object, channel)
        if WellEventSegment.__custom_init__ is not None:
            WellEventSegment.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellEventSegmentSpec(WellEvent):
    """
    WellEventSegmentSpec

    Attributes:
        compsegs_segment_number (CompsegsSegmentNumber): One of [AssignedBySimulator, Exported]
        length_and_depth (LengthAndDepth): One of [INC, ABS]
        pressure_drop (PressureDrop): One of [H--, HF-, HFA]
        single_segment_after_last_perforation (bool): Single Segment After Last Perforation
        single_segment_before_first_perforation (bool): Single Segment Before First Perforation
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.compsegs_segment_number: CompsegsSegmentNumber = CompsegsSegmentNumber.AssignedBySimulator
        self.length_and_depth: LengthAndDepth = LengthAndDepth.ABS
        self.pressure_drop: PressureDrop = PressureDrop.HF_
        self.single_segment_after_last_perforation: bool = False
        self.single_segment_before_first_perforation: bool = False
        WellEvent.__init__(self, pb2_object, channel)
        if WellEventSegmentSpec.__custom_init__ is not None:
            WellEventSegmentSpec.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellEventState(WellEvent):
    """
    WellEventState

    Attributes:
        well_state (WellState): One of [OPEN, SHUT, STOP]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.well_state: WellState = WellState.OPEN
        WellEvent.__init__(self, pb2_object, channel)
        if WellEventState.__custom_init__ is not None:
            WellEventState.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellEventTimeline(PdmObjectBase):
    """
    WellEventTimeline

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellEventTimeline.__custom_init__ is not None:
            WellEventTimeline.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_control_event(self, event_date: str="2024-01-01", well_path: Optional[WellPath]=None, control_mode: ControlMode=ControlMode.ORAT, control_value: float=0.000000000000000e+00, bhp_limit: float=0.000000000000000e+00, oil_rate: float=0.000000000000000e+00, water_rate: float=0.000000000000000e+00, gas_rate: float=0.000000000000000e+00, is_producer: bool=True) -> WellEventControl:
        """
        Add a well control event to the timeline

        Arguments:
            event_date (str): Event Date (YYYY-MM-DD)
            well_path (Optional[WellPath]): Well Path
            control_mode (ControlMode): One of [ORAT, WRAT, GRAT, LRAT, RESV, BHP, THP]
            control_value (float): Control Value
            bhp_limit (float): BHP Limit [bar]
            oil_rate (float): Oil Rate [Sm3/day]
            water_rate (float): Water Rate [Sm3/day]
            gas_rate (float): Gas Rate [Sm3/day]
            is_producer (bool): Is Producer
        Returns:
            WellEventControl
        """
        return self._call_pdm_method_return_value("AddControlEvent", WellEventControl, event_date=event_date, well_path=well_path, control_mode=control_mode, control_value=control_value, bhp_limit=bhp_limit, oil_rate=oil_rate, water_rate=water_rate, gas_rate=gas_rate, is_producer=is_producer)


    def add_insert_date_event_internal(self, event_date: str="2024-01-01", comment: str="") -> InsertDateEvent:
        """
        Add a date that is emitted as a DATES keyword even when no other event falls on it

        Arguments:
            event_date (str): Event Date (YYYY-MM-DD)
            comment (str): Comment emitted below the generated date
        Returns:
            InsertDateEvent
        """
        return self._call_pdm_method_return_value("AddInsertDateEventInternal", InsertDateEvent, event_date=event_date, comment=comment)


    def add_keyword_event_internal(self, event_date: str="2024-01-01", keyword_name: str="", item_names: List[str]=[], item_types: List[str]=[], item_values: List[str]=[]) -> KeywordEvent:
        """
        Add a schedule-level keyword event to the timeline (not tied to a well)

        Arguments:
            event_date (str): Event Date (YYYY-MM-DD)
            keyword_name (str): Keyword Name
            item_names (List[str]): Item Names
            item_types (List[str]): Item Types
            item_values (List[str]): Item Values
        Returns:
            KeywordEvent
        """
        return self._call_pdm_method_return_value("AddKeywordEventInternal", KeywordEvent, event_date=event_date, keyword_name=keyword_name, item_names=item_names, item_types=item_types, item_values=item_values)


    def add_perf_event(self, event_date: str="2024-01-01", well_path: Optional[WellPath]=None, start_md: float=0.000000000000000e+00, end_md: float=0.000000000000000e+00, diameter: float=2.160000000000000e-01, skin_factor: float=0.000000000000000e+00, state: State=State.OPEN, completion_number: int=0) -> WellEventPerf:
        """
        Add a perforation event to the timeline

        Arguments:
            event_date (str): Event Date (YYYY-MM-DD)
            well_path (Optional[WellPath]): Well Path
            start_md (float): Start Measured Depth
            end_md (float): End Measured Depth
            diameter (float): Diameter [m]
            skin_factor (float): Skin Factor
            state (State): One of [OPEN, SHUT]
            completion_number (int): Completion Number (for COMPLUMP, 0 = none)
        Returns:
            WellEventPerf
        """
        return self._call_pdm_method_return_value("AddPerfEvent", WellEventPerf, event_date=event_date, well_path=well_path, start_md=start_md, end_md=end_md, diameter=diameter, skin_factor=skin_factor, state=state, completion_number=completion_number)


    def add_raw_text_event_internal(self, event_date: str="2024-01-01", text: str="", placement: Placement=Placement.AFTER_DATE, anchor_keyword: str="", priority: int=0) -> RawTextEvent:
        """
        Add raw text at a specific position in a dated schedule section

        Arguments:
            event_date (str): Event Date (YYYY-MM-DD)
            text (str): Raw schedule text
            placement (Placement): One of [AFTER_DATE, BEFORE_KEYWORD, AFTER_KEYWORD, END_OF_DATE]
            anchor_keyword (str): Keyword used for before/after placement
            priority (int): Ascending order among raw text events at the same position
        Returns:
            RawTextEvent
        """
        return self._call_pdm_method_return_value("AddRawTextEventInternal", RawTextEvent, event_date=event_date, text=text, placement=placement, anchor_keyword=anchor_keyword, priority=priority)


    def add_segment_event(self, event_date: str="2024-01-01", well_path: Optional[WellPath]=None, start_md: float=0.000000000000000e+00, end_md: float=0.000000000000000e+00, inner_diameter: float=1.500000000000000e-01, roughness: float=1.000000000000000e-05, fixed_segment_length: float=0.000000000000000e+00, min_segment_length: float=0.000000000000000e+00, max_segment_length: float=0.000000000000000e+00) -> WellEventSegment:
        """
        Add a segment event to the timeline

        Arguments:
            event_date (str): Event Date (YYYY-MM-DD)
            well_path (Optional[WellPath]): Well Path
            start_md (float): Start Measured Depth
            end_md (float): End Measured Depth
            inner_diameter (float): Inner Diameter [m]
            roughness (float): Roughness [m]
            fixed_segment_length (float): Fixed Segment Length [m] (0 = not set)
            min_segment_length (float): Min Segment Length [m] (0 = not set)
            max_segment_length (float): Max Segment Length [m] (0 = not set)
        Returns:
            WellEventSegment
        """
        return self._call_pdm_method_return_value("AddSegmentEvent", WellEventSegment, event_date=event_date, well_path=well_path, start_md=start_md, end_md=end_md, inner_diameter=inner_diameter, roughness=roughness, fixed_segment_length=fixed_segment_length, min_segment_length=min_segment_length, max_segment_length=max_segment_length)


    def add_segment_spec_event(self, event_date: str="2024-01-01", well_path: Optional[WellPath]=None, pressure_drop: str="", length_and_depth: str="", compsegs_segment_number: str="", single_segment_before_first_perforation: Optional[bool]=None, single_segment_after_last_perforation: Optional[bool]=None) -> WellEventSegmentSpec:
        """
        Add a SEGMENTSPEC event to the timeline

        Arguments:
            event_date (str): Event Date (YYYY-MM-DD)
            well_path (Optional[WellPath]): Well Path (top-level well path)
            pressure_drop (str): WELSEGS pressure drop components (H--, HF- or HFA). Empty keeps the current segment setting
            length_and_depth (str): WELSEGS length and depth (INC or ABS). Empty keeps the current segment setting
            compsegs_segment_number (str): COMPSEGS segment number (Exported or AssignedBySimulator). Empty keeps the current segment setting
            single_segment_before_first_perforation (Optional[bool]): Merge the segments before the first perforation. None keeps the current segment setting
            single_segment_after_last_perforation (Optional[bool]): Merge the segments after the last perforation. None keeps the current segment setting
        Returns:
            WellEventSegmentSpec
        """
        return self._call_pdm_method_return_value("AddSegmentSpecEvent", WellEventSegmentSpec, event_date=event_date, well_path=well_path, pressure_drop=pressure_drop, length_and_depth=length_and_depth, compsegs_segment_number=compsegs_segment_number, single_segment_before_first_perforation="" if single_segment_before_first_perforation is None else single_segment_before_first_perforation, single_segment_after_last_perforation="" if single_segment_after_last_perforation is None else single_segment_after_last_perforation)


    def add_state_event(self, event_date: str="2024-01-01", well_path: Optional[WellPath]=None, well_state: WellState=WellState.OPEN) -> WellEventState:
        """
        Add a well state event to the timeline

        Arguments:
            event_date (str): Event Date (YYYY-MM-DD)
            well_path (Optional[WellPath]): Well Path
            well_state (WellState): One of [OPEN, SHUT, STOP]
        Returns:
            WellEventState
        """
        return self._call_pdm_method_return_value("AddStateEvent", WellEventState, event_date=event_date, well_path=well_path, well_state=well_state)


    def add_valve_event(self, event_date: str="2024-01-01", well_path: Optional[WellPath]=None, measured_depth: float=0.000000000000000e+00, valve_type: ValveType=ValveType.ICV, state: State=State.OPEN, flow_coefficient: float=7.000000000000000e-01, area: float=1.000000000000000e-04, aicd_strength: float=2.100000000000000e-04, aicd_density_calib_fluid: float=1.000000000000000e+03, aicd_viscosity_calib_fluid: float=1.000000000000000e+00, aicd_vol_flow_exp: float=2.100000000000000e+00, aicd_visc_func_exp: float=5.000000000000000e-01) -> WellEventValve:
        """
        Add a valve event to the timeline

        Arguments:
            event_date (str): Event Date (YYYY-MM-DD)
            well_path (Optional[WellPath]): Well Path
            measured_depth (float): Measured Depth
            valve_type (ValveType): One of [ICV, ICD, AICD]
            state (State): One of [OPEN, SHUT]
            flow_coefficient (float): Flow Coefficient
            area (float): Area [m2]
            aicd_strength (float): AICD Strength
            aicd_density_calib_fluid (float): AICD Density of Calibration Fluid [kg/m3]
            aicd_viscosity_calib_fluid (float): AICD Viscosity of Calibration Fluid [cP]
            aicd_vol_flow_exp (float): AICD Volume Flow Rate Exponent
            aicd_visc_func_exp (float): AICD Viscosity Function Exponent
        Returns:
            WellEventValve
        """
        return self._call_pdm_method_return_value("AddValveEvent", WellEventValve, event_date=event_date, well_path=well_path, measured_depth=measured_depth, valve_type=valve_type, state=state, flow_coefficient=flow_coefficient, area=area, aicd_strength=aicd_strength, aicd_density_calib_fluid=aicd_density_calib_fluid, aicd_viscosity_calib_fluid=aicd_viscosity_calib_fluid, aicd_vol_flow_exp=aicd_vol_flow_exp, aicd_visc_func_exp=aicd_visc_func_exp)


    def add_well_keyword_event_internal(self, event_date: str="2024-01-01", well_path: Optional[WellPath]=None, keyword_name: str="", item_names: List[str]=[], item_types: List[str]=[], item_values: List[str]=[]) -> WellEventKeyword:
        """
        Add a well keyword event to the timeline

        Arguments:
            event_date (str): Event Date (YYYY-MM-DD)
            well_path (Optional[WellPath]): Well Path
            keyword_name (str): Keyword Name
            item_names (List[str]): Item Names
            item_types (List[str]): Item Types
            item_values (List[str]): Item Values
        Returns:
            WellEventKeyword
        """
        return self._call_pdm_method_return_value("AddWellKeywordEventInternal", WellEventKeyword, event_date=event_date, well_path=well_path, keyword_name=keyword_name, item_names=item_names, item_types=item_types, item_values=item_values)


    def add_wellspec_event(self, event_date: str="2024-01-01", well_path: Optional[WellPath]=None, group_name: str="", allow_cross_flow: bool=True, reference_depth: Optional[float]=None, well_type: WellTypeForExport=WellTypeForExport.OIL) -> WellEventWellSpec:
        """
        Add a WELLSPEC event to the timeline

        Arguments:
            event_date (str): Event Date (YYYY-MM-DD)
            well_path (Optional[WellPath]): Well Path
            group_name (str): Group Name
            allow_cross_flow (bool): Allow Well Cross-Flow
            reference_depth (Optional[float]): Reference Depth
            well_type (WellTypeForExport): One of [OIL, GAS, WATER, LIQUID]
        Returns:
            WellEventWellSpec
        """
        return self._call_pdm_method_return_value("AddWellspecEvent", WellEventWellSpec, event_date=event_date, well_path=well_path, group_name=group_name, allow_cross_flow=allow_cross_flow, reference_depth="" if reference_depth is None else reference_depth, well_type=well_type)


    def events(self) -> List[WellEvent]:
        """Events

        Returns:
             List[WellEvent]
        """
        return self.children("Events", WellEvent)


    def generate_schedule(self, eclipse_case: Optional[Reservoir]=None, export_msw_for_wells: List[WellPath]=[], first_date_as_comment: bool=True, align_columns: bool=False) -> DataContainerString:
        """
        Generate Eclipse schedule text for all wells in the collection

        Arguments:
            eclipse_case (Optional[Reservoir]): Optional grid case (Eclipse, Roff or corner point). Without a case, the grid-dependent keywords (WELSPECS, COMPORD, COMPDAT, COMPLUMP, WELSEGS, COMPSEGS, WSEGVALV, WSEGAICD) are skipped and reported as WARNING comments in the schedule header
            export_msw_for_wells (List[WellPath]): Wells for which multi-segment-well keywords (WELSEGS, COMPSEGS, WSEGVALV, WSEGAICD) are exported
            first_date_as_comment (bool): Emit the first (simulation-start) date as a comment instead of a DATES keyword
            align_columns (bool): Emit a column-header comment and right-aligned, fixed-width columns instead of the compact form
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("GenerateSchedule", DataContainerString, eclipse_case=eclipse_case, export_msw_for_wells=export_msw_for_wells, first_date_as_comment=first_date_as_comment, align_columns=align_columns)


    def query_event_dates(self, start_date: str="", end_date: str="", well_paths: List[WellPath]=[], event_types: List[str]=[]) -> DataContainerString:
        """
        Sorted, unique dates of the events matching the filters, as ISO date-time strings

        Arguments:
            start_date (str): Earliest date to include (inclusive). Empty: no limit
            end_date (str): Latest date to include (inclusive). A date-only value means midnight, excluding events later that day. Empty: no limit
            well_paths (List[WellPath]): Only include events for these wells. Empty: events for all wells and schedule events
            event_types (List[str]): Event types (SEGMENT, PERF, VALVE, ...) or keyword names (WCONHIST, ...). Empty: all events
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("QueryEventDates", DataContainerString, start_date=start_date, end_date=end_date, well_paths=well_paths, event_types=event_types)


    def query_wells_with_events(self, start_date: str="", end_date: str="", event_types: List[str]=[]) -> DataContainerString:
        """
        Sorted names of the well paths with events matching the filters. Well path names must be unique within the well path collection

        Arguments:
            start_date (str): Earliest date to include (inclusive). Empty: no limit
            end_date (str): Latest date to include (inclusive). A date-only value means midnight, excluding events later that day. Empty: no limit
            event_types (List[str]): Event types (SEGMENT, PERF, VALVE, ...) or keyword names (WCONHIST, ...). Empty: all events
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("QueryWellsWithEvents", DataContainerString, start_date=start_date, end_date=end_date, event_types=event_types)


    def set_timestamp(self, timestamp: str="") -> None:
        """
        Apply well events up to a given timestamp

        Arguments:
            timestamp (str): Timestamp (YYYY-MM-DD). Empty: the date of the last event
        Returns:
            
        """
        self._call_pdm_method_void("SetTimestamp", timestamp=timestamp)


class WellEventType(WellEvent):
    """
    WellEventType

    Attributes:
        well_type (WellType): One of [OIL_PRODUCER, GAS_PRODUCER, WATER_PRODUCER, WATER_INJECTOR, GAS_INJECTOR]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.well_type: WellType = WellType.OIL_PRODUCER
        WellEvent.__init__(self, pb2_object, channel)
        if WellEventType.__custom_init__ is not None:
            WellEventType.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellEventValve(WellEvent):
    """
    WellEventValve

    Attributes:
        aicd_density_calib_fluid (float): AICD Density of Calibration Fluid [kg/m3]
        aicd_strength (float): AICD Strength
        aicd_visc_func_exp (float): AICD Viscosity Function Exponent
        aicd_viscosity_calib_fluid (float): AICD Viscosity of Calibration Fluid [cP]
        aicd_vol_flow_exp (float): AICD Volume Flow Rate Exponent
        area (float): Area [m2]
        flow_coefficient (float): Flow Coefficient
        measured_depth (float): Measured Depth
        state (State): One of [OPEN, SHUT]
        valve_template (Optional[ValveTemplate]): Valve Template
        valve_type (ValveType): One of [ICV, ICD, AICD]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.aicd_density_calib_fluid: float = 1.000000000000000e+03
        self.aicd_strength: float = 2.100000000000000e-04
        self.aicd_visc_func_exp: float = 5.000000000000000e-01
        self.aicd_viscosity_calib_fluid: float = 1.000000000000000e+00
        self.aicd_vol_flow_exp: float = 2.100000000000000e+00
        self.area: float = 1.000000000000000e-04
        self.flow_coefficient: float = 7.000000000000000e-01
        self.measured_depth: float = 0.000000000000000e+00
        self.state: State = State.OPEN
        self.valve_template: Optional[ValveTemplate] = None
        self.valve_type: ValveType = ValveType.ICV
        WellEvent.__init__(self, pb2_object, channel)
        if WellEventValve.__custom_init__ is not None:
            WellEventValve.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellEventWellSpec(WellEvent):
    """
    WellEventWellSpec

    Attributes:
        allow_cross_flow (bool): Allow Cross-Flow
        group_name (str): Group Name
        reference_depth (Optional[float]): Reference Depth
        well_type (WellTypeForExport): One of [OIL, GAS, WATER, LIQUID]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.allow_cross_flow: bool = True
        self.group_name: str = ""
        self.reference_depth: Optional[float] = None
        self.well_type: WellTypeForExport = WellTypeForExport.OIL
        WellEvent.__init__(self, pb2_object, channel)
        if WellEventWellSpec.__custom_init__ is not None:
            WellEventWellSpec.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class PlotCurve(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if PlotCurve.__custom_init__ is not None:
            PlotCurve.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellLogPlotCurve(PlotCurve):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PlotCurve.__init__(self, pb2_object, channel)
        if WellLogPlotCurve.__custom_init__ is not None:
            WellLogPlotCurve.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellLogExtractionCurve(WellLogPlotCurve):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        WellLogPlotCurve.__init__(self, pb2_object, channel)
        if WellLogExtractionCurve.__custom_init__ is not None:
            WellLogExtractionCurve.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellLogFileInterface(WellLog):
    """
    Attributes:
        file_name (Optional[str]): Filename
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.file_name: Optional[str] = None
        WellLog.__init__(self, pb2_object, channel)
        if WellLogFileInterface.__custom_init__ is not None:
            WellLogFileInterface.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellLogLasFile(WellLogFileInterface):
    """
    Attributes:
        name (str): 
        well_name (str): 
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.name: str = ""
        self.well_name: str = ""
        WellLogFileInterface.__init__(self, pb2_object, channel)
        if WellLogLasFile.__custom_init__ is not None:
            WellLogLasFile.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellLogPlotCollection(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellLogPlotCollection.__custom_init__ is not None:
            WellLogPlotCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def new_well_log_plot(self, case: Optional[Reservoir]=None, well_path: Optional[WellPath]=None, property_type: str="", property_name: str="", time_step: int=0) -> WellLogPlot:
        """
        Create a new well log plot

        Arguments:
            case (Optional[Reservoir]): Case
            well_path (Optional[WellPath]): Well Path
            property_type (str): Property Type
            property_name (str): Property Name
            time_step (int): Time Step
        Returns:
            WellLogPlot
        """
        return self._call_pdm_method_return_value("NewWellLogPlot", WellLogPlot, case=case, well_path=well_path, property_type=property_type, property_name=property_name, time_step=time_step)


    def well_log_plots(self) -> List[WellLogPlot]:
        """

        Returns:
             List[WellLogPlot]
        """
        return self.children("WellLogPlots", WellLogPlot)


class WellLogPlotTrack(Plot):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        Plot.__init__(self, pb2_object, channel)
        if WellLogPlotTrack.__custom_init__ is not None:
            WellLogPlotTrack.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def add_extraction_curve(self, case: Optional[Reservoir]=None, well_path: Optional[WellPath]=None, property_type: str="", property_name: str="", time_step: int=0) -> WellLogExtractionCurve:
        """
        Create a well log extraction curve

        Arguments:
            case (Optional[Reservoir]): Case
            well_path (Optional[WellPath]): Well Path
            property_type (str): Property Type
            property_name (str): Property Name
            time_step (int): Time Step
        Returns:
            WellLogExtractionCurve
        """
        return self._call_pdm_method_return_value("AddExtractionCurve", WellLogExtractionCurve, case=case, well_path=well_path, property_type=property_type, property_name=property_name, time_step=time_step)


class WellPathAicdParameters(PdmObjectBase):
    """
    Attributes:
        critical_water_liquid_fraction_emul (Optional[float]): Critical Water in Liquid Fraction for emulsions
        density_calibration_fluid (Optional[float]): Calibration Fluid Density (kg/m^3)
        device_open (bool): Device Open?
        exponent_gas_density (Optional[float]): Density Exponent of Gas Fraction
        exponent_gas_viscosity (Optional[float]): Viscosity Exponent of Gas Fraction
        exponent_oil_density (Optional[float]): Density Exponent of Oil Fraction
        exponent_oil_viscosity (Optional[float]): Viscosity Exponent of Oil Fraction
        exponent_water_density (Optional[float]): Density Exponent of Water Fraction
        exponent_water_viscosity (Optional[float]): Viscosity Exponent of Water Fraction
        max_flow_rate (Optional[float]): Max Flow Rate for AICD Device (m^3 / day)
        max_ratio_of_emulsion_visc (Optional[float]): Max Ratio of Emulsion to Continuous Viscosity
        strength_aicd (Optional[float]): Strength of AICD
        viscosity_calibration_fluid (Optional[float]): Calibration Fluid Viscosity (cP)
        viscosity_function_exponent (Optional[float]): Viscosity Function Exponent
        viscosity_transition_region_emul (Optional[float]): Emulsion Viscosity Transition Region
        volume_flow_rate_exponent (Optional[float]): Volume Flow Rate Exponent
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.critical_water_liquid_fraction_emul: Optional[float] = None
        self.density_calibration_fluid: Optional[float] = None
        self.device_open: bool = True
        self.exponent_gas_density: Optional[float] = None
        self.exponent_gas_viscosity: Optional[float] = None
        self.exponent_oil_density: Optional[float] = None
        self.exponent_oil_viscosity: Optional[float] = None
        self.exponent_water_density: Optional[float] = None
        self.exponent_water_viscosity: Optional[float] = None
        self.max_flow_rate: Optional[float] = None
        self.max_ratio_of_emulsion_visc: Optional[float] = None
        self.strength_aicd: Optional[float] = None
        self.viscosity_calibration_fluid: Optional[float] = None
        self.viscosity_function_exponent: Optional[float] = None
        self.viscosity_transition_region_emul: Optional[float] = None
        self.volume_flow_rate_exponent: Optional[float] = None
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellPathAicdParameters.__custom_init__ is not None:
            WellPathAicdParameters.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class FileWellPath(WellPath):
    """
    Well Paths Loaded From File

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        WellPath.__init__(self, pb2_object, channel)
        if FileWellPath.__custom_init__ is not None:
            FileWellPath.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellPathCompletionSettings(PdmObjectBase):
    """
    Attributes:
        allow_well_cross_flow (bool): Allow Well Cross-Flow
        auto_well_shut_in (AutoWellShutIn): One of [SHUT, STOP]
        drainage_radius_for_pi (Optional[float]): Drainage Radius for PI
        fluid_in_place_region (int): Fluid In-Place Region
        gas_inflow_eq (GasInflowEq): One of [STD, R-G, P-P, GPP]
        group_name_for_export (str): Group Name
        hydrostatic_density (HydrostaticDensity): One of [SEG, AVG]
        reference_depth_for_export (Optional[float]): BHP Reference Depth
        well_bore_fluid_pvt_table (int): Wellbore Fluid PVT table
        well_name_for_export (str): Well Name
        well_type_for_export (WellTypeForExport): One of [OIL, GAS, WATER, LIQUID]
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.allow_well_cross_flow: bool = True
        self.auto_well_shut_in: AutoWellShutIn = AutoWellShutIn.STOP
        self.drainage_radius_for_pi: Optional[float] = None
        self.fluid_in_place_region: int = 0
        self.gas_inflow_eq: GasInflowEq = GasInflowEq.STD
        self.group_name_for_export: str = ""
        self.hydrostatic_density: HydrostaticDensity = HydrostaticDensity.SEG
        self.reference_depth_for_export: Optional[float] = None
        self.well_bore_fluid_pvt_table: int = 0
        self.well_name_for_export: str = ""
        self.well_type_for_export: WellTypeForExport = WellTypeForExport.OIL
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellPathCompletionSettings.__custom_init__ is not None:
            WellPathCompletionSettings.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellPathCompletions(PdmObjectBase):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellPathCompletions.__custom_init__ is not None:
            WellPathCompletions.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def fishbones(self) -> Optional[FishbonesCollection]:
        """Fishbones

        Returns:
             FishbonesCollection
        """
        children = self.children("Fishbones", FishbonesCollection)
        return children[0] if len(children) > 0 else None


    def perforations(self) -> Optional[PerforationCollection]:
        """Perforations

        Returns:
             PerforationCollection
        """
        children = self.children("Perforations", PerforationCollection)
        return children[0] if len(children) > 0 else None


    def segments(self) -> Optional[SegmentCollection]:
        """Segments

        Returns:
             SegmentCollection
        """
        children = self.children("Segments", SegmentCollection)
        return children[0] if len(children) > 0 else None


    def valves(self) -> Optional[ValveCollection]:
        """Valves

        Returns:
             ValveCollection
        """
        children = self.children("Valves", ValveCollection)
        return children[0] if len(children) > 0 else None


class WellPathEnsemble(ModeledWellPath):
    """
    A modeled well path where the trajectory is geo-guided for each realization of a reservoir grid ensemble. The well targets define the default trajectory. Only targets located inside the bounding box of the grid, including depth, are moved into the zone defined by the placement type. Changes to the configuration or targets recompute the ensemble automatically.

    Attributes:
        bottom_surface (Optional[SurfaceInterface]): Bottom Surface
        cell_filter (Optional[CellFilter]): Cell Filter
        depth_offset (float): Depth Offset
        fraction (float): Fraction
        grid_ensemble (Optional[ReservoirGridEnsemble]): Grid Ensemble
        is_computed (bool): Computed
        perforation_filter (Optional[CellFilter]): Perforation Filter
        placement_type (PlacementType): One of [CELL_FILTER, TWO_SURFACES, SURFACE_AND_OFFSET]
        time_step (int): Time Step
        top_surface (Optional[SurfaceInterface]): Top Surface
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.bottom_surface: Optional[SurfaceInterface] = None
        self.cell_filter: Optional[CellFilter] = None
        self.depth_offset: float = 1.000000000000000e+02
        self.fraction: float = 5.000000000000000e-01
        self.grid_ensemble: Optional[ReservoirGridEnsemble] = None
        self.is_computed: bool = False
        self.perforation_filter: Optional[CellFilter] = None
        self.placement_type: PlacementType = PlacementType.CELL_FILTER
        self.time_step: int = 0
        self.top_surface: Optional[SurfaceInterface] = None
        ModeledWellPath.__init__(self, pb2_object, channel)
        if WellPathEnsemble.__custom_init__ is not None:
            WellPathEnsemble.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def compute(self, ) -> None:
        """
        Compute the geo-guided well path geometry for each realization of the grid ensemble using the current settings and default well targets. Fails if the geometry could not be computed for any realization. The default trajectory is used for realizations where the computation fails, and the failures are logged.

        Arguments:
            
        Returns:
            
        """
        self._call_pdm_method_void("Compute")


class Fracture(CheckableNamedObject):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        CheckableNamedObject.__init__(self, pb2_object, channel)
        if Fracture.__custom_init__ is not None:
            Fracture.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellPathFracture(Fracture):
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        Fracture.__init__(self, pb2_object, channel)
        if WellPathFracture.__custom_init__ is not None:
            WellPathFracture.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellPathGeometry(PdmObjectBase):
    """
    Class containing the geometry of a modeled Well Path

    Attributes:
        air_gap (float): Air Gap
        attached_to_parent_well (bool): Attached to Parent Well
        link_reference_point_updates (bool): Link Reference Point
        md_at_first_target (float): MD at First Target
        reference_point (List[float]): UTM Reference Point
        show_spheres (bool): Spheres
        use_auto_generated_target_at_sea_level (bool): Generate Target at Sea Level
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.air_gap: float = 0.000000000000000e+00
        self.attached_to_parent_well: bool = False
        self.link_reference_point_updates: bool = False
        self.md_at_first_target: float = 0.000000000000000e+00
        self.reference_point: List[float] = [0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00]
        self.show_spheres: bool = True
        self.use_auto_generated_target_at_sea_level: bool = True
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellPathGeometry.__custom_init__ is not None:
            WellPathGeometry.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def append_well_target(self, coordinate: List[float]=[0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00], absolute: bool=False, use_fixed_azimuth: bool=False, use_fixed_inclination: bool=False, fixed_azimuth_value: float=0.000000000000000e+00, fixed_inclination_value: float=0.000000000000000e+00) -> WellPathTarget:
        """
        Create and Add New Well Target

        Arguments:
            coordinate (List[float]): Coordinate
            absolute (bool): Relative or Absolute Coordinate
            use_fixed_azimuth (bool): 
            use_fixed_inclination (bool): 
            fixed_azimuth_value (float): [Degrees]
            fixed_inclination_value (float): [Degrees]
        Returns:
            WellPathTarget
        """
        return self._call_pdm_method_return_value("AppendWellTarget", WellPathTarget, coordinate=coordinate, absolute=absolute, use_fixed_azimuth=use_fixed_azimuth, use_fixed_inclination=use_fixed_inclination, fixed_azimuth_value=fixed_azimuth_value, fixed_inclination_value=fixed_inclination_value)


    def auto_generated_target(self) -> Optional[WellPathTarget]:
        """Auto Generated Target

        Returns:
             WellPathTarget
        """
        children = self.children("AutoGeneratedTarget", WellPathTarget)
        return children[0] if len(children) > 0 else None


    def well_path_targets(self) -> List[WellPathTarget]:
        """Well Targets

        Returns:
             List[WellPathTarget]
        """
        return self.children("WellPathTargets", WellPathTarget)


class WellPathSicdParameters(PdmObjectBase):
    """
    Attributes:
        calibration_density (Optional[float]): Calibration Fluid Density
        calibration_viscosity (Optional[float]): Calibration Fluid Viscosity
        device_open (bool): Device Open?
        eml_crt (Optional[float]): Local Water in Liquid Fraction (EMLCRT)
        eml_max (Optional[float]): Max Emulsion Viscosity to Cont Phase Viscosity (EMLMAX)
        eml_trans (Optional[float]): Width of Transition Zone (EMLTRNS)
        max_calib_rate (Optional[float]): Max Surface Flow Rate (CALRATE)
        strength (Optional[float]): Strength of the SICD device
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.calibration_density: Optional[float] = None
        self.calibration_viscosity: Optional[float] = None
        self.device_open: bool = True
        self.eml_crt: Optional[float] = None
        self.eml_max: Optional[float] = None
        self.eml_trans: Optional[float] = None
        self.max_calib_rate: Optional[float] = None
        self.strength: Optional[float] = 1.000000000000000e+00
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellPathSicdParameters.__custom_init__ is not None:
            WellPathSicdParameters.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellPathTarget(PdmObjectBase):
    """
    Class containing the Well Target definition

    Attributes:
        azimuth (float): Azi(deg)
        dogleg1 (float): DL in
        dogleg2 (float): DL out
        estimated_azimuth (float): Est Azi(deg)
        estimated_dogleg1 (float): Est DL in
        estimated_dogleg2 (float): Est DL out
        estimated_inclination (float): Est Inc(deg)
        inclination (float): Inc(deg)
        target_measured_depth (float): MD
        target_point (List[float]): Relative Coord
        use_fixed_azimuth (bool): Azi
        use_fixed_inclination (bool): Inc
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.azimuth: float = 0.000000000000000e+00
        self.dogleg1: float = 3.000000000000000e+00
        self.dogleg2: float = 3.000000000000000e+00
        self.estimated_azimuth: float = 0.000000000000000e+00
        self.estimated_dogleg1: float = 0.000000000000000e+00
        self.estimated_dogleg2: float = 0.000000000000000e+00
        self.estimated_inclination: float = 0.000000000000000e+00
        self.inclination: float = 0.000000000000000e+00
        self.target_measured_depth: float = 0.000000000000000e+00
        self.target_point: List[float] = [0.000000000000000e+00, 0.000000000000000e+00, 0.000000000000000e+00]
        self.use_fixed_azimuth: bool = False
        self.use_fixed_inclination: bool = False
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellPathTarget.__custom_init__ is not None:
            WellPathTarget.__custom_init__(self, pb2_object=pb2_object, channel=channel)

class WellPathValve(CheckableNamedObject):
    """
    Attributes:
        is_open (bool): Valve is Open
        start_measured_depth (float): Start MD
    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        self.is_open: bool = True
        self.start_measured_depth: float = 0.000000000000000e+00
        CheckableNamedObject.__init__(self, pb2_object, channel)
        if WellPathValve.__custom_init__ is not None:
            WellPathValve.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def template(self, ) -> Optional[ValveTemplate]:
        """
        Valve Template

        Arguments:
            
        Returns:
            ValveTemplate
        """
        return self._call_pdm_method_return_optional_value("template", ValveTemplate)


class WellPathCollection(PdmObjectBase):
    """
    Collection of Well Paths

    """
    __custom_init__ = None #: Assign a custom init routine to be run at __init__

    def __init__(self, pb2_object: Optional[PdmObject_pb2.PdmObject]=None, channel: Optional[grpc.Channel]=None) -> None:
        PdmObjectBase.__init__(self, pb2_object, channel)
        if WellPathCollection.__custom_init__ is not None:
            WellPathCollection.__custom_init__(self, pb2_object=pb2_object, channel=channel)

    def event_timeline(self) -> Optional[WellEventTimeline]:
        """Event Timeline

        Returns:
             WellEventTimeline
        """
        children = self.children("EventTimeline", WellEventTimeline)
        return children[0] if len(children) > 0 else None


    def import_well_log_files(self, well_log_files: List[str]=[], well_log_folder: str="") -> DataContainerString:
        """
        Import LAS files and attach them to the well paths with matching names

        Arguments:
            well_log_files (List[str]): Well log files to import
            well_log_folder (str): Folder to import all well log files from. Also used to resolve relative file paths.
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("importWellLogFiles", DataContainerString, well_log_files=well_log_files, well_log_folder=well_log_folder)


    def import_well_path(self, file_name: str="") -> WellPath:
        """
        

        Arguments:
            file_name (str): 
        Returns:
            WellPath
        """
        return self._call_pdm_method_return_value("ImportWellPath", WellPath, file_name=file_name)


    def import_well_path_from_points_internal(self, name: str="", coordinate_x_key: str="", coordinate_y_key: str="", coordinate_z_key: str="", coordinate_md_key: str="") -> PointBasedWellPath:
        """
        

        Arguments:
            name (str): 
            coordinate_x_key (str): 
            coordinate_y_key (str): 
            coordinate_z_key (str): 
            coordinate_md_key (str): 
        Returns:
            PointBasedWellPath
        """
        return self._call_pdm_method_return_value("ImportWellPathFromPointsInternal", PointBasedWellPath, name=name, coordinate_x_key=coordinate_x_key, coordinate_y_key=coordinate_y_key, coordinate_z_key=coordinate_z_key, coordinate_md_key=coordinate_md_key)


    def import_well_paths(self, well_path_files: List[str]=[], well_path_folder: str="") -> DataContainerString:
        """
        Import well paths from files and/or all well path files in a folder

        Arguments:
            well_path_files (List[str]): Well path files to import
            well_path_folder (str): Folder to import all well path files from. Also used to resolve relative file paths.
        Returns:
            DataContainerString
        """
        return self._call_pdm_method_return_value("importWellPaths", DataContainerString, well_path_files=well_path_files, well_path_folder=well_path_folder)


    def set_msw_name_grouping(self, msw_name_grouping: str="") -> None:
        """
        

        Arguments:
            msw_name_grouping (str): 
        Returns:
            
        """
        self._call_pdm_method_void("setMswNameGrouping", msw_name_grouping=msw_name_grouping)


    def well_paths(self) -> List[FileWellPath]:
        """Well Paths

        Returns:
             List[FileWellPath]
        """
        return self.children("WellPaths", FileWellPath)


def class_dict() -> Dict[str, Type[PdmObjectBase]]:
    classes : Dict[str, Type[PdmObjectBase]] = {}
    classes['Case'] = Case
    classes['CellColors'] = CellColors
    classes['CellFilter'] = CellFilter
    classes['CellFilterCollection'] = CellFilterCollection
    classes['CellPropertyFilter'] = CellPropertyFilter
    classes['CellRangeFilter'] = CellRangeFilter
    classes['CheckableNamedObject'] = CheckableNamedObject
    classes['ColorLegend'] = ColorLegend
    classes['ColorLegendCollection'] = ColorLegendCollection
    classes['ColorLegendItem'] = ColorLegendItem
    classes['CombinedFilter'] = CombinedFilter
    classes['CommandRouter'] = CommandRouter
    classes['CompletionTemplateCollection'] = CompletionTemplateCollection
    classes['CornerPointCase'] = CornerPointCase
    classes['CurveIntersection'] = CurveIntersection
    classes['CustomSegmentInterval'] = CustomSegmentInterval
    classes['DataAnalyticsCollection'] = DataAnalyticsCollection
    classes['DataContainerEnum'] = DataContainerEnum
    classes['DataContainerFloat'] = DataContainerFloat
    classes['DataContainerString'] = DataContainerString
    classes['DataContainerTime'] = DataContainerTime
    classes['DataFilterCollection'] = DataFilterCollection
    classes['DepthSurface'] = DepthSurface
    classes['DepthTrackPlot'] = DepthTrackPlot
    classes['DiameterRoughnessInterval'] = DiameterRoughnessInterval
    classes['EclipseCase'] = EclipseCase
    classes['EclipseCaseEnsemble'] = EclipseCaseEnsemble
    classes['EclipseContourMap'] = EclipseContourMap
    classes['EclipseResult'] = EclipseResult
    classes['EclipseView'] = EclipseView
    classes['ElasticProperties'] = ElasticProperties
    classes['ElasticPropertyScaling'] = ElasticPropertyScaling
    classes['ElasticPropertyScalingCollection'] = ElasticPropertyScalingCollection
    classes['EmCase'] = EmCase
    classes['EnsembleCurveSet'] = EnsembleCurveSet
    classes['EnsembleCurveSetCollection'] = EnsembleCurveSetCollection
    classes['EnsembleStatisticsSurface'] = EnsembleStatisticsSurface
    classes['EnsembleSurface'] = EnsembleSurface
    classes['EnsembleWellLogs'] = EnsembleWellLogs
    classes['FaciesInitialPressureConfig'] = FaciesInitialPressureConfig
    classes['FaciesProperties'] = FaciesProperties
    classes['FaultDistance'] = FaultDistance
    classes['FaultDistanceCollection'] = FaultDistanceCollection
    classes['FaultInView'] = FaultInView
    classes['FaultInViewCollection'] = FaultInViewCollection
    classes['FileSummaryCase'] = FileSummaryCase
    classes['FileWellPath'] = FileWellPath
    classes['Fishbones'] = Fishbones
    classes['FishbonesCollection'] = FishbonesCollection
    classes['FormationFilter'] = FormationFilter
    classes['FormationNames'] = FormationNames
    classes['Fracture'] = Fracture
    classes['FractureSurface'] = FractureSurface
    classes['FractureTemplate'] = FractureTemplate
    classes['FractureTemplateCollection'] = FractureTemplateCollection
    classes['GenericView'] = GenericView
    classes['GeoMechCase'] = GeoMechCase
    classes['GeoMechCellColors'] = GeoMechCellColors
    classes['GeoMechContourMap'] = GeoMechContourMap
    classes['GeoMechPart'] = GeoMechPart
    classes['GeoMechPartCollection'] = GeoMechPartCollection
    classes['GeoMechResult'] = GeoMechResult
    classes['GeoMechView'] = GeoMechView
    classes['GridCaseGroup'] = GridCaseGroup
    classes['GridCaseSurface'] = GridCaseSurface
    classes['GridSummaryCase'] = GridSummaryCase
    classes['HistogramPlot'] = HistogramPlot
    classes['ImportedWellLog'] = ImportedWellLog
    classes['InsertDateEvent'] = InsertDateEvent
    classes['IntersectionCollection'] = IntersectionCollection
    classes['KeywordEvent'] = KeywordEvent
    classes['MeshFractureTemplate'] = MeshFractureTemplate
    classes['ModeledWellPath'] = ModeledWellPath
    classes['MswSettings'] = MswSettings
    classes['MudWeightWindowParameters'] = MudWeightWindowParameters
    classes['MultiPlot'] = MultiPlot
    classes['MultiSummaryPlot'] = MultiSummaryPlot
    classes['NamedObject'] = NamedObject
    classes['NonDarcyPerforationParameters'] = NonDarcyPerforationParameters
    classes['NonNetLayers'] = NonNetLayers
    classes['OsduWellLog'] = OsduWellLog
    classes['OsduWellPath'] = OsduWellPath
    classes['PdmNestedCollectionBase'] = PdmNestedCollectionBase
    classes['PdmObjectBase'] = PdmObjectBase
    classes['Perforation'] = Perforation
    classes['PerforationCollection'] = PerforationCollection
    classes['Plot'] = Plot
    classes['PlotCurve'] = PlotCurve
    classes['PlotWindow'] = PlotWindow
    classes['PointBasedWellPath'] = PointBasedWellPath
    classes['Polygon'] = Polygon
    classes['PolygonCollection'] = PolygonCollection
    classes['PressureTable'] = PressureTable
    classes['PressureTableItem'] = PressureTableItem
    classes['Project'] = Project
    classes['PropertyFilter'] = PropertyFilter
    classes['RawTextEvent'] = RawTextEvent
    classes['RegularFileSurface'] = RegularFileSurface
    classes['RegularSurface'] = RegularSurface
    classes['ResampleData'] = ResampleData
    classes['Reservoir'] = Reservoir
    classes['ReservoirGridEnsemble'] = ReservoirGridEnsemble
    classes['RimPolygonAppearance'] = RimPolygonAppearance
    classes['RimPolygonContainer'] = RimPolygonContainer
    classes['RimRoffCaseSumo'] = RimRoffCaseSumo
    classes['RimStatisticalCalculation'] = RimStatisticalCalculation
    classes['RoffCase'] = RoffCase
    classes['SegmentCollection'] = SegmentCollection
    classes['SegmentInterval'] = SegmentInterval
    classes['SimulationWell'] = SimulationWell
    classes['StimPlanFractureTemplate'] = StimPlanFractureTemplate
    classes['StimPlanModel'] = StimPlanModel
    classes['StimPlanModelCollection'] = StimPlanModelCollection
    classes['StimPlanModelPlot'] = StimPlanModelPlot
    classes['StimPlanModelPlotCollection'] = StimPlanModelPlotCollection
    classes['StimPlanModelTemplate'] = StimPlanModelTemplate
    classes['StimPlanModelTemplateCollection'] = StimPlanModelTemplateCollection
    classes['SummaryCase'] = SummaryCase
    classes['SummaryCaseSumo'] = SummaryCaseSumo
    classes['SummaryEnsemble'] = SummaryEnsemble
    classes['SummaryPlot'] = SummaryPlot
    classes['SummaryPlotCollection'] = SummaryPlotCollection
    classes['Surface'] = Surface
    classes['SurfaceCollection'] = SurfaceCollection
    classes['SurfaceInterface'] = SurfaceInterface
    classes['TextAnnotation'] = TextAnnotation
    classes['ThermalFractureTemplate'] = ThermalFractureTemplate
    classes['TriangleGeometry'] = TriangleGeometry
    classes['TriangulatedSurface'] = TriangulatedSurface
    classes['ValveCollection'] = ValveCollection
    classes['ValveTemplate'] = ValveTemplate
    classes['ValveTemplateCollection'] = ValveTemplateCollection
    classes['View'] = View
    classes['ViewWindow'] = ViewWindow
    classes['WbsParameters'] = WbsParameters
    classes['WellBoreStabilityPlot'] = WellBoreStabilityPlot
    classes['WellEvent'] = WellEvent
    classes['WellEventControl'] = WellEventControl
    classes['WellEventKeyword'] = WellEventKeyword
    classes['WellEventPerf'] = WellEventPerf
    classes['WellEventSegment'] = WellEventSegment
    classes['WellEventSegmentSpec'] = WellEventSegmentSpec
    classes['WellEventState'] = WellEventState
    classes['WellEventTimeline'] = WellEventTimeline
    classes['WellEventType'] = WellEventType
    classes['WellEventValve'] = WellEventValve
    classes['WellEventWellSpec'] = WellEventWellSpec
    classes['WellLog'] = WellLog
    classes['WellLogExtractionCurve'] = WellLogExtractionCurve
    classes['WellLogFileInterface'] = WellLogFileInterface
    classes['WellLogLasFile'] = WellLogLasFile
    classes['WellLogPlot'] = WellLogPlot
    classes['WellLogPlotCollection'] = WellLogPlotCollection
    classes['WellLogPlotCurve'] = WellLogPlotCurve
    classes['WellLogPlotTrack'] = WellLogPlotTrack
    classes['WellPath'] = WellPath
    classes['WellPathAicdParameters'] = WellPathAicdParameters
    classes['WellPathCollection'] = WellPathCollection
    classes['WellPathCompletionSettings'] = WellPathCompletionSettings
    classes['WellPathCompletions'] = WellPathCompletions
    classes['WellPathEnsemble'] = WellPathEnsemble
    classes['WellPathFracture'] = WellPathFracture
    classes['WellPathGeometry'] = WellPathGeometry
    classes['WellPathSicdParameters'] = WellPathSicdParameters
    classes['WellPathTarget'] = WellPathTarget
    classes['WellPathTimeIn'] = WellPathTimeIn
    classes['WellPathValve'] = WellPathValve
    classes['WellTargetClusterStatistics'] = WellTargetClusterStatistics
    classes['WellTargetMapping'] = WellTargetMapping
    return classes

def class_from_keyword(class_keyword : str) -> Optional[Type[PdmObjectBase]]:
    all_classes = class_dict()
    if class_keyword in all_classes.keys():
        return all_classes[class_keyword]
    return None
