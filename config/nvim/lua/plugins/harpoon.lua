local function files()
    return require("harpoon"):list()
end

return {
    "ThePrimeagen/harpoon",
    branch = "harpoon2",
    dependencies = { "nvim-lua/plenary.nvim" },
    keys = {
        { "<leader>ht", function() require("harpoon").ui:toggle_quick_menu(files()) end, desc = "Harpoon menu" },
        { "<leader>ha", function() files():add() end, desc = "Harpoon add file" },
        { "<leader>hd", function() files():remove() end, desc = "Harpoon remove file" },
        { "<leader>hp", function() files():prev({ ui_nav_wrap = true }) end, desc = "Harpoon previous file" },
        { "<leader>hn", function() files():next({ ui_nav_wrap = true }) end, desc = "Harpoon next file" },
    },
    opts = { settings = { save_on_toggle = true } },
    config = function(_, opts)
        require("harpoon"):setup(opts)
    end,
}
