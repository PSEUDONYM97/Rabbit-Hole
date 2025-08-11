<script>
  import { onMount } from 'svelte';
  import SearchInput from '$lib/components/SearchInput.svelte';
  import NodeContent from '$lib/components/NodeContent.svelte';
  import DepthSlider from '$lib/components/DepthSlider.svelte';
  import ModeToggle from '$lib/components/ModeToggle.svelte';
  import MiniMap from '$lib/components/MiniMap.svelte';
  import { api } from '$lib/api.js';
  
  let currentTopic = '';
  let currentDepth = 'middle_school';
  let currentMode = 'fact';
  let nodeContent = '';
  let journey = [];
  let isGenerating = false;
  let backendHealth = null;
  let currentController = null; // For canceling streams
  let dynamicSuggestions = [];
  
  // Dynamic suggestion pools by category
  const suggestionPools = {
    science: ['quantum mechanics', 'photosynthesis', 'DNA replication', 'black holes', 'neural networks', 'mitosis', 'gravity waves', 'particle physics', 'climate change', 'evolution'],
    nature: ['why cats purr', 'how birds migrate', 'octopus intelligence', 'butterfly metamorphosis', 'whale songs', 'plant communication', 'mushroom networks', 'bee dancing', 'firefly bioluminescence', 'arctic survival'],
    technology: ['artificial intelligence', 'blockchain', 'quantum computing', 'neural implants', 'fusion energy', '3D printing', 'gene editing', 'space elevators', 'brain interfaces', 'renewable energy'],
    culture: ['ancient civilizations', 'language evolution', 'music theory', 'architectural marvels', 'culinary traditions', 'storytelling', 'human migration', 'art movements', 'mythology', 'writing systems'],
    space: ['Mars exploration', 'space-time', 'exoplanets', 'cosmic radiation', 'dark matter', 'stellar formation', 'galactic collisions', 'wormholes', 'space stations', 'asteroid mining'],
    body: ['how dreams work', 'muscle memory', 'immune system', 'brain plasticity', 'circadian rhythms', 'memory formation', 'aging process', 'sensory perception', 'emotional processing', 'healing mechanisms']
  };
  
  function generateDynamicSuggestions() {
    const categories = Object.keys(suggestionPools);
    const suggestions = [];
    
    // Pick 4 random suggestions from different categories
    for (let i = 0; i < 4; i++) {
      const category = categories[Math.floor(Math.random() * categories.length)];
      const pool = suggestionPools[category];
      const suggestion = pool[Math.floor(Math.random() * pool.length)];
      
      // Avoid duplicates
      if (!suggestions.includes(suggestion)) {
        suggestions.push(suggestion);
      } else {
        i--; // Try again
      }
    }
    
    dynamicSuggestions = suggestions;
  }

  // Check backend health on mount and generate suggestions
  onMount(async () => {
    backendHealth = await api.checkHealth();
    generateDynamicSuggestions();
  });

  async function handleSearch(event) {
    const topic = event.detail.topic;
    currentTopic = topic;
    addToJourney(currentTopic);
    await generateContent(topic);
  }
  
  async function handleDepthChange(event) {
    currentDepth = event.detail.depth;
    if (currentTopic) {
      await generateContent(currentTopic);
    }
  }
  
  async function handleModeChange(event) {
    currentMode = event.detail.mode;
    if (currentTopic) {
      await generateContent(currentTopic);
    }
  }
  
  async function generateContent(topic) {
    // Cancel any ongoing stream
    if (currentController) {
      currentController.abort();
    }
    
    isGenerating = true;
    currentController = new AbortController();
    nodeContent = `# ${api.displayTopic(topic)}\n\n🧠 Generating content...\n\nQwen2.5:7b is thinking about "${topic}" at ${currentDepth} level...`;
    
    try {
      await api.generateContentStream(
        topic, 
        currentDepth, 
        currentMode, 
        (content) => {
          // Update content in real-time as chunks arrive
          nodeContent = content;
        },
        currentController.signal
      );
    } catch (error) {
      if (error.name !== 'AbortError') {
        nodeContent = `# Error\n\nFailed to generate content for "${topic}". Please check that the backend is running and try again.\n\n**Error:** ${error.message}`;
      }
    } finally {
      isGenerating = false;
      currentController = null;
    }
  }
  
  function addToJourney(topic) {
    // Don't duplicate the current topic
    if (journey.length === 0 || journey[journey.length - 1].topic !== topic) {
      journey = [...journey, { topic, timestamp: Date.now() }];
    }
  }
  
  async function handleNodeClick(event) {
    const topic = event.detail.topic;
    currentTopic = api.formatTopic(topic);
    addToJourney(currentTopic);
    await generateContent(currentTopic);
  }
</script>

<svelte:head>
  <title>🐰 Rabbit Hole</title>
</svelte:head>

<div class="container mx-auto px-4 py-8 max-w-6xl">
  <!-- Header -->
  <header class="text-center mb-12">
    <h1 class="text-4xl font-bold text-gray-900 mb-4">
      🐰 Rabbit Hole
    </h1>
    <p class="text-xl text-gray-600 mb-4">
      The infinite, adaptive encyclopedia of curiosity
    </p>
    
    <!-- Backend Status -->
    {#if backendHealth}
      <div class="mb-6 flex justify-center">
        <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full text-sm
                   {backendHealth.status === 'healthy' 
                     ? 'bg-green-100 text-green-700 border border-green-200' 
                     : 'bg-red-100 text-red-700 border border-red-200'}">
          <div class="w-2 h-2 rounded-full 
                     {backendHealth.status === 'healthy' ? 'bg-green-400' : 'bg-red-400'}"></div>
          {backendHealth.status === 'healthy' 
            ? `🤖 Qwen2.5:7b Ready` 
            : `⚠️ AI Offline`}
        </div>
      </div>
    {/if}
    
    <SearchInput on:search={handleSearch} />
  </header>

  {#if currentTopic}
    <!-- Controls -->
    <div class="flex flex-col md:flex-row gap-6 mb-8">
      <div class="flex-1">
        <DepthSlider 
          value={currentDepth} 
          on:change={handleDepthChange} 
        />
      </div>
      <div class="flex-shrink-0">
        <ModeToggle 
          value={currentMode} 
          on:change={handleModeChange} 
        />
      </div>
    </div>

    <!-- Main Content Area -->
    <div class="grid grid-cols-1 lg:grid-cols-4 gap-8">
      <!-- Node Content -->
      <div class="lg:col-span-3">
        <div class="mb-4 flex justify-end">
          <button
            class="px-4 py-2 text-sm border border-gray-300 text-gray-700 rounded-lg 
                   hover:border-gray-400 hover:bg-gray-50 transition-all duration-200 
                   flex items-center gap-2 font-medium {isGenerating ? 'opacity-50 cursor-not-allowed' : ''}"
            on:click={() => generateContent(currentTopic)}
            disabled={isGenerating}
          >
            🔄 Regenerate
          </button>
        </div>
        <NodeContent 
          content={nodeContent} 
          on:nodeClick={handleNodeClick}
        />
      </div>
      
      <!-- Mini Map Sidebar -->
      <div class="lg:col-span-1">
        <MiniMap {journey} {currentTopic} />
      </div>
    </div>
  {:else}
    <!-- Landing State -->
    <div class="text-center py-16">
      <div class="prose prose-lg mx-auto mb-8">
        <h2>Start Your Journey</h2>
        <p>Search for anything that sparks your curiosity, or try one of these:</p>
      </div>
      
      <!-- Dynamic Try Suggestions -->
      <div class="flex flex-wrap justify-center gap-3 mb-8">
        {#each dynamicSuggestions as suggestion}
          <button
            class="px-4 py-2 bg-gradient-to-r from-rabbit-500 to-rabbit-600 text-white rounded-lg 
                   hover:from-rabbit-600 hover:to-rabbit-700 transform hover:scale-105 
                   transition-all duration-200 shadow-md hover:shadow-lg font-medium"
            on:click={() => handleSearch({detail: {topic: suggestion}})}
          >
            "{suggestion}"
          </button>
        {/each}
      </div>
      
      <!-- Regenerate Button -->
      <div class="flex justify-center">
        <button
          class="px-6 py-2 border border-gray-300 text-gray-700 rounded-lg 
                 hover:border-gray-400 hover:bg-gray-50 transition-all duration-200 
                 flex items-center gap-2 font-medium"
          on:click={generateDynamicSuggestions}
        >
          🎲 More Ideas
        </button>
      </div>
      
      <div class="prose prose-lg mx-auto mt-8">
        <p class="text-gray-600">Every click becomes a new adventure. Every question leads to fascinating connections.</p>
      </div>
    </div>
  {/if}
</div>