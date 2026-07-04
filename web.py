from IPython.display import display, HTML
import base64
import os

def get_local_image_b64(brand_name):
    # Handle specific naming logic to match uploaded files
    # Example: 'Mercedes-Benz' -> 'MERCEDES.png'
    base_name = brand_name.split('-')[0].split(' ')[0] 
    names_to_try = [brand_name, brand_name.upper(), base_name, base_name.upper()]
    
    for name in names_to_try:
        path = f"{name}.png"
        if os.path.exists(path):
            with open(path, "rb") as f:
                return f"data:image/png;base64," + base64.b64encode(f.read()).decode()
    return None

html_content = """
<!DOCTYPE html>
<html lang='en'>
<head>
    <meta charset='UTF-8'>
    <meta name='viewport' content='width=device-width, initial-scale=1.0'>
    <title>The Cars World | Pakistan's Virtual Showroom</title>
    <script src='https://cdn.tailwindcss.com'></script>
    <link href='https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;800&display=swap' rel='stylesheet'>
    <style>
        body { font-family: 'Poppins', sans-serif; background-color: #050505; color: white; margin: 0; overflow-x: hidden; }
        .glass { background: rgba(255, 255, 255, 0.03); backdrop-filter: blur(15px); border: 1px solid rgba(255, 255, 255, 0.1); }
        .glow-text { text-shadow: 0 0 20px rgba(59, 130, 246, 0.6); }
        .hero-bg {
            background: linear-gradient(rgba(0,0,0,0.4), rgba(0,0,0,0.8)), url('https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=1920&q=80');
            background-size: cover; background-position: center; height: 100vh;
        }
        .cat-bg {
            background: linear-gradient(rgba(0,0,0,0.7), rgba(0,0,0,0.9)), url('https://images.unsplash.com/photo-1552519507-da3b142c6e3d?auto=format&fit=crop&w=1920&q=80');
            background-size: cover; background-position: center; background-attachment: fixed;
        }
        .card-hover:hover { transform: translateY(-8px); box-shadow: 0 15px 40px rgba(59, 130, 246, 0.3); transition: all 0.4s; border-color: rgba(59, 130, 246, 0.5); }
        
        /* Logo Box Styling */
        .logo-container { background: white; padding: 15px; border-radius: 20px; margin-bottom: 15px; display: flex; align-items: center; justify-content: center; width: 100%; height: 120px; overflow: hidden; }
        .brand-logo { width: 100%; height: 100%; object-fit: contain; }
        
        .car-image { height: 180px; width: 100%; object-fit: cover; border-radius: 15px; margin-bottom: 15px; }
        .modal-blur { backdrop-filter: blur(10px) brightness(0.3); }
        input:focus { outline: none; border-color: #3b82f6; box-shadow: 0 0 10px rgba(59, 130, 246, 0.5); }
    </style>
</head>
<body>
    <div id='app'>
        <nav class='fixed top-0 w-full z-40 px-8 py-6 flex justify-between items-center glass border-b-0'>
            <div class='text-2xl font-extrabold tracking-tighter glow-text cursor-pointer' onclick='showPage("hero")'>THE CARS WORLD</div>
            <div class='space-x-8 text-sm uppercase tracking-widest hidden md:flex'>
                <a href='#' onclick='showPage("hero")' class='hover:text-blue-400'>Home</a>
                <a href='#' onclick='showPage("categories")' class='hover:text-blue-400'>Showroom</a>
            </div>
        </nav>

        <section id='hero' class='flex flex-col items-center justify-center text-center hero-bg p-6'>
            <div class='animate-fade-in'>
                <h1 class='text-6xl md:text-9xl font-extrabold mb-4 glow-text tracking-tighter'>THE CARS WORLD</h1>
                <p class='text-xl md:text-2xl font-light tracking-widest mb-10 opacity-70'>Pakistan's Premium Automotive Portal</p>
                <button onclick='showPage("categories")' class='px-12 py-5 bg-blue-600 text-white font-bold rounded-full hover:bg-white hover:text-black transition-all duration-500 transform hover:scale-105 uppercase tracking-widest shadow-2xl'>Explore Now</button>
            </div>
        </section>

        <section id='categories' class='hidden min-h-screen pt-32 p-10 cat-bg'>
            <div class='max-w-7xl mx-auto'>
                <h2 class='text-5xl font-extrabold mb-12 text-center'>Select Category</h2>
                <div class='grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6' id='category-grid'></div>
            </div>
        </section>

        <section id='brands' class='hidden min-h-screen pt-32 p-10 bg-black'>
            <div class='max-w-7xl mx-auto'>
                <div class='flex flex-col md:flex-row justify-between items-center mb-12 gap-6'>
                    <button onclick='showPage("categories")' class='text-blue-400'>← Back to Categories</button>
                    <input type='text' id='brand-search' placeholder='Search Brands...' onkeyup='filterBrands()' class='glass px-6 py-3 rounded-full w-full md:w-96 text-white'>
                    <h2 class='text-3xl font-bold' id='brand-title'>Brands</h2>
                </div>
                <div class='grid grid-cols-2 md:grid-cols-4 lg:grid-cols-5 gap-8' id='brand-grid'></div>
            </div>
        </section>

        <section id='listings' class='hidden min-h-screen pt-32 p-10 bg-[#0a0a0a]'>
            <div class='max-w-7xl mx-auto'>
                <button onclick='showPage("brands")' class='mb-6 text-blue-400'>← Back to Brands</button>
                <h2 class='text-4xl font-bold mb-10' id='listing-title'>Car Models</h2>
                <div class='grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8' id='listing-grid'></div>
            </div>
        </section>

        <div id='details-modal' class='fixed inset-0 z-50 hidden flex items-center justify-center p-4 modal-blur overflow-y-auto'>
            <div class='glass max-w-4xl w-full rounded-3xl p-8 relative'>
                <button onclick='closeModal()' class='absolute top-6 right-6 text-gray-400 hover:text-white text-2xl'>&times;</button>
                <div id='modal-content'></div>
            </div>
        </div>
    </div>

    <script>
        const categories = [
            { name: 'Hatchbacks', icon: '🚗' }, { name: 'Sedans', icon: '🚘' },
            { name: 'SUVs', icon: '⛰️' }, { name: 'Luxury', icon: '💎' }, { name: 'Electric', icon: '⚡' }
        ];

        const carData = {
            'Toyota': [{ name: 'Corolla Altis', price: '7,500,000', engine: '1.6L', hp: '138 hp', fuel: '13 KM/L', features: ['Safety Sense', 'Sunroof'], img: 'https://images.unsplash.com/photo-1621007947382-bb3c3994e3fb?auto=format&fit=crop&w=800&q=80' }],
            'Honda': [{ name: 'Civic RS', price: '9,900,000', engine: '1.5L Turbo', hp: '173 hp', fuel: '12 KM/L', features: ['Turbo', 'LED Lights'], img: 'https://images.unsplash.com/photo-1594070319944-7c0c6380b182?auto=format&fit=crop&w=800&q=80' }]
        };

        let allBrands = [];
        let currentCategory = '';

        function showPage(pageId) {
            ['hero', 'categories', 'brands', 'listings'].forEach(id => document.getElementById(id).classList.add('hidden'));
            document.getElementById(pageId).classList.remove('hidden');
            if(pageId === 'categories') renderCategories();
        }

        function renderCategories() {
            const grid = document.getElementById('category-grid');
            grid.innerHTML = '';
            categories.forEach(cat => {
                const card = document.createElement('div');
                card.className = 'glass p-10 rounded-3xl text-center card-hover cursor-pointer';
                card.innerHTML = `<div class='text-4xl mb-4'>${cat.icon}</div><h3 class='text-xl font-bold'>${cat.name}</h3>`;
                card.onclick = () => { currentCategory = cat.name; showBrands(); };
                grid.appendChild(card);
            });
        }

        function showBrands() {
            showPage('brands');
            document.getElementById('brand-title').innerText = `${currentCategory} Brands`;
            renderBrandGrid(allBrands);
        }

        function renderBrandGrid(brandList) {
            const grid = document.getElementById('brand-grid');
            grid.innerHTML = '';
            brandList.forEach(brand => {
                const card = document.createElement('div');
                card.className = 'glass p-4 rounded-3xl text-center card-hover cursor-pointer flex flex-col items-center';
                // Logo container with white bg for visibility
                const logoHtml = brand.logo ? `<div class='logo-container'><img class='brand-logo' src='${brand.logo}'></div>` : `<div class='logo-container bg-gray-800 text-white flex items-center justify-center font-bold'>NO LOGO</div>`;
                // Brand name text below logo
                card.innerHTML = `${logoHtml}<span class='text-lg font-bold tracking-tight text-white/90 uppercase'>${brand.name}</span>`;
                card.onclick = () => showListings(brand.name);
                grid.appendChild(card);
            });
        }

        function filterBrands() {
            const query = document.getElementById('brand-search').value.toLowerCase();
            const filtered = allBrands.filter(b => b.name.toLowerCase().includes(query));
            renderBrandGrid(filtered);
        }

        function showListings(brandName) {
            showPage('listings');
            document.getElementById('listing-title').innerText = `${brandName} ${currentCategory}`;
            const grid = document.getElementById('listing-grid');
            grid.innerHTML = '';
            const models = carData[brandName] || [{ name: 'Premium Model', price: 'TBA', engine: '1.5L', img: 'https://images.unsplash.com/photo-1494976388531-d1058494cdd8?auto=format&fit=crop&w=800&q=80' }];
            
            models.forEach(car => {
                const card = document.createElement('div');
                card.className = 'glass p-5 rounded-3xl card-hover cursor-pointer group';
                card.innerHTML = `<img src='${car.img}' class='car-image group-hover:scale-105 transition-transform'><h3 class='text-2xl font-bold mb-2'>${car.name}</h3><div class='flex justify-between items-center mb-4'><span class='text-blue-400 font-bold'>PKR ${car.price}</span></div><button onclick='openDetails("${brandName}", "${car.name}")' class='w-full py-3 bg-blue-600 rounded-xl font-semibold'>View Details</button>`;
                grid.appendChild(card);
            });
        }

        function openDetails(brand, carName) {
            const car = carData[brand]?.find(c => c.name === carName) || { name: carName, price: 'TBA', engine: '1.5L', features: ['AC'], hp: '120 hp', fuel: '15 KM/L', img: 'https://images.unsplash.com/photo-1494976388531-d1058494cdd8?auto=format&fit=crop&w=800&q=80' };
            document.getElementById('modal-content').innerHTML = `<div class='grid grid-cols-1 md:grid-cols-2 gap-8'><img src='${car.img}' class='w-full rounded-2xl'><div><h2 class='text-4xl font-bold mb-4'>${car.name}</h2><div class='space-y-3 mb-6'><p>Engine: <span class='text-gray-400'>${car.engine}</span></p><p>Power: <span class='text-gray-400'>${car.hp}</span></p><p>Price: <span class='text-blue-400 font-bold'>PKR ${car.price}</span></p></div><button onclick='alert("Inquiry sent!")' class='w-full py-4 bg-white text-black font-bold rounded-xl'>Book Test Drive</button></div></div>`;
            document.getElementById('details-modal').classList.remove('hidden');
        }

        function closeModal() { document.getElementById('details-modal').classList.add('hidden'); }
    </script>
</body>
</html>
"""

brand_list = ['Toyota', 'Honda', 'Suzuki', 'Kia', 'Hyundai', 'MG', 'Changan', 'DFSK', 'Dongfeng', 'Depal', 'BYD', 'BMW', 'Mercedes-Benz', 'Audi', 'Volkswagen']
brands_data = []
for b in brand_list:
    img_data = get_local_image_b64(b)
    brands_data.append({"name": b, "logo": img_data})

final_html = html_content.replace("let allBrands = [];", f"let allBrands = {brands_data};")
b64_v14 = base64.b64encode(final_html.encode()).decode()

display(HTML(f"""
    <div style="text-align: center; padding: 20px; background: #0a0a0a; border-radius: 15px; border: 1px solid #333;">
        <h3 style="color: white;">The Cars World - V14 (Logo + Text Integration)</h3>
        <p style="color: #aaa;">Auto-matching for TOYOTA.png, AUDI.png, MERCEDES.png, etc.</p>
        <a href="data:text/html;base64,{b64_v14}" target="_blank"
           style="display: inline-block; padding: 14px 28px; background: #3b82f6; color: white; text-decoration: none; border-radius: 8px; font-weight: bold; margin-top: 10px;">
           Open Full Experience
        </a>
    </div>
"""))

