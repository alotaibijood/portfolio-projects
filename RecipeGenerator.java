import java.util.Scanner;
import java.net.HttpURLConnection;
import java.net.URL;
import java.io.OutputStream;
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import org.json.JSONObject;
import org.json.JSONArray;

public class RecipeGenerator {

private static final String API_KEY = "[insert key here]";
private static final String MODEL = "mistralai/Mistral-7B-Instruct-v0.3";
private static HttpURLConnection conn;
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        System.out.print("Enter ingredients (comma-separated): ");
        String ingredients = scanner.nextLine().trim();

        while (ingredients == "") {
            System.out.print("No ingredients entered. Please try again: ");
            ingredients = scanner.nextLine().trim();
        }

        System.out.println(generateRecipe(ingredients));
        scanner.close();
    }
    
    public static String generateRecipe(String ingredients) {
        try {
            String prompt = "Create a detailed recipe using the following ingredients: " + ingredients +
                ". Include a recipe title, list of ingredients, and cooking steps. Don't include any extra text.";

            JSONObject requestData = new JSONObject();
            requestData.put("inputs", prompt);
            requestData.put("parameters", new JSONObject().put("max_length", 300).put("temperature", 0.7).put("top_p", 0.9)); // To avoid gibberish/randomness while maintaining creativity

            URL url = new URL("https://api-inference.huggingface.co/models/" + MODEL);
            conn = (HttpURLConnection) url.openConnection();
            conn.setRequestMethod("POST");
            conn.setRequestProperty("Authorization", "Bearer " + API_KEY);
            conn.setRequestProperty("Content-Type", "application/json");
            conn.setDoOutput(true);

            OutputStream os = conn.getOutputStream();
            os.write(requestData.toString().getBytes());
            os.flush();
            os.close();

            BufferedReader in = new BufferedReader(new InputStreamReader(conn.getInputStream()));
            StringBuilder response = new StringBuilder();
            String line;
            while ((line = in.readLine()) != null) {
                response.append(line);
            }
            in.close();

            JSONArray jsonResponse = new JSONArray(response.toString());
            return jsonResponse.getJSONObject(0).getString("generated_text");
            
        } catch (java.net.UnknownHostException e) {
            return "Error: Network issue, please check your internet connection.";
        } catch (java.net.SocketTimeoutException e) {
            return "Error: API request timed out. Try again later.";
        } catch (org.json.JSONException e) {
            return "Error: Unexpected response format from API.";
        } catch(IOException e) {
            try{
                int responseCode = conn.getResponseCode();
                if (responseCode == 401) {
                    return "Error: Invalid API key. Please check your API key.";
                } else if (responseCode == 403) {
                    return "Error: API key does not have permission to access this model.";
                } else {
                    return "Error: API request failed with response code " + responseCode;
                }
            } catch (IOException ex) {
                return "Error: Unable to retrieve API response. Possible network failure.";
            }
        }catch (Exception e) {
            return "Error: " + e.getMessage();
        }
    }
}