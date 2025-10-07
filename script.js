document.getElementById("upload-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    
    const fileInput = document.getElementById("image-upload");
    if (!fileInput.files[0]) {
        alert("Please select an image first!");
        return;
    }

    // Show loading state
    document.getElementById("loading").style.display = "block";
    
    try {
        // TESTING: Comment out the actual fetch and use mock response
        // const response = await fetch("http://127.0.0.1:5000/predict", {
        //     method: "POST",
        //     body: formData
        // });
        // const data = await response.json();
        
        // TEMPORARY: Use this mock data to verify frontend works
        const data = {
            disease: "Leaf Blast",
            details: "Spindle-shaped lesions on leaves, stems, and panicles.",
            next_steps: "Apply Tricyclazole or Azoxystrobin fungicides."
        };
        
        // Display results
        document.getElementById("disease-name").textContent = data.disease;
        document.getElementById("disease-details").textContent = data.details;
        document.getElementById("next-steps").textContent = data.next_steps;
        
    } catch (error) {
        console.error("Error:", error);
        alert("Error: " + error.message);
    } finally {
        document.getElementById("loading").style.display = "none";
    }
});