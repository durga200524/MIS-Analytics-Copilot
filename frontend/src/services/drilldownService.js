import axios from "axios";

const API_URL = "http://127.0.0.1:8000";

export const getDrilldownData = async (filename, filters = {}) => {
  try {
    const response = await axios.get(
      `${API_URL}/drilldown/${filename}`,
      {
        params: {
          project: filters.project,
          developer: filters.developer,
          location: filters.location,
          status: filters.status,
          month: filters.month,
          search: filters.search,
        },
      }
    );

    return response.data;
  } catch (error) {
    console.error("Error fetching drilldown data:", error);
    throw error;
  }
};