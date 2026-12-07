class Appartus extends Modulo {
    constructor(co, config) {
        super(co, config);
        this.name = "Appartus";
        this.parent = "#svg_area";
        this.fetched = false
    }

    init() {
        super.init()
        let me = this
        me.version = "1.0.0"
        me.supertitle = ""
        me.fontSize = 10
        // Drawing Size
        me.height = me.step * 21.0
        me.width = me.step * 29.7 / 2
        me.ox = 0
        me.oy = 0
        // View Size
        me.w = parseInt($(me.parent).css('width'));
        me.h = parseInt($(me.parent).css('height'));
        d3.select(me.parent).selectAll("svg").remove();
        me.vis = d3.select(me.parent).append("svg")
            .attr("viewBox", "0 0 " + me.w + " " + me.h)
            .attr("width", me.w)
            .attr("height", me.h)
        me.svg = me.vis.append('g')
            .attr("id", me.code)
            .attr("width", me.width)
            .attr("height", me.height)
            .append("svg:g")
            .attr("id", "print_area")
            .attr("transform", "translate(0,0)")

    }


    drawAppartus() {
        let me = this;
        let a = me.datum.payload
        let ox = 0.5, oy = 1.5
        // Statistics
        console.log(a.all_gems)
        me.filename = a.rid
        me.artefatto = me.back.append("g")
            .attr("class", "artefatto")
            .attr("id", "artefatto_" + a.rid)
            .attr("transform", "translate(" + ox * me.step + "," + oy * me.step + ")")
        me.artefatto.append('rect')
            .attr("class", "rect_top")
            .attrs({
                "x": 0 * me.step,
                "y": me.step * 0,
                "rx": me.step * 0.1,
                "ry": me.step * 0.1,
                "width": me.step * (29.7 / 2 - 1.75),
                "height": me.step * 2.5
            })
            .style("fill", "#ffffff")
            .style("stroke", "black")
            .style("stroke-width", "1pt")
        me.artefatto.append('rect')
            .attr("class", "rect_bottom")
            .attr("id", "rectbot")
            .attrs({"x": 0, "y": me.step * 2.75, "rx": me.step * 0.1, "ry": me.step * 0.1, "width": (me.step * (29.7 / 2 - 1.75)), "height": me.step * 15.75})
            .style("fill", "#ffffff")
            .style("stroke", "black")
            .style("stroke-width", "1pt")
        me.artefatto.append('text')
            .attrs({"x": me.step * 0, "y": (-0.25) * me.step})
            .styles({"font-family": me.titleFont, "font-size": me.fontSize * 3 + "pt", "text-anchor": "start"})
            .text(a.name)
        // me.artefatto.append('text')
        //     .attrs({"x": me.step * 13.75, "y": -0.25 * me.step})
        //     .styles({"font-family": "Wellfleet", "font-size": me.fontSize * 4 + "pt", "text-anchor": "end"})
        //     .text(a.power)
        let basex = 0.5
        let basey = 15.5
        if (a.power >= 25) {
            me.artefatto.append("circle")
                .attrs({"cx": (basex + 12.5) * me.step, "cy": (basey - 15.50) * me.step, "r": 0.55 * me.step})
                .styles({"fill": "none", "stroke-width": "2pt", "stroke-dasharray": "", "stroke": "gray"})
            if (a.power >= 50) {
                me.artefatto.append("circle")
                    .attrs({"cx": (basex + 12.5) * me.step, "cy": (basey - 15.50) * me.step, "r": 0.60 * me.step})
                    .styles({"fill": "none", "stroke-width": "2pt", "stroke-dasharray": "", "stroke": "silver"})
            }
        }
        me.artefatto.append("circle")
                .attrs({"cx":(basex+12.5)*me.step,"cy":(basey-15.50)*me.step,"r":0.5*me.step})
                .styles({"fill":"white","stroke-width":"2pt","stroke-dasharray":"","stroke":"black"})
        me.artefatto.append('text')
            .attrs({"x":(basex+12.5)*me.step,"y":(basey-15.35)*me.step})
            .styles({"font-family":me.altFont, "font-size":me.fontSize*2+"pt", "text-anchor":"middle"})
            .text(a.power)
        let lh = 0.5 * 2 / 3 * me.step
        let delx = 4
        let metrics = [
            {x: (delx * 0) + 0.25, y: 0.5, label: "Maîtrise", value: a.mastery},
            {x: (delx * 1) + 0.25, y: 1, label: "Créateur", value: a.creator},
            {x: (delx * 0) + 0.25, y: 1.5, label: "Activation", value: a.pdr},
            {x: (delx * 0) + 0.25, y: 2.0, label: "Période", value: a.period_str},
            {x: (delx * 1) + 0.25, y: 2, label: "Matériaux", value: a.materials},
            {x: (delx * 0) + 0.25, y: 1, label: "Jet", value: a.roll},
            {x: (delx * 1) + 0.25, y: 1.5, label: "Categorie", value: a.category_str},
            {x: (delx * 1) + 0.25, y: 0.5, label: "Prix", value: a.price+" sols"},
            // {x: (delx * 2) + 0.25, y: 0.5, label: "", value: "", "id": "met9"},
            // {x: (delx * 2) + 0.25, y: 1, label: "Modif. Init", value: me.signed(a.mod_ini), "id": "met10"},
            // {x: (delx * 2) + 0.25, y: 1.5, label: "Modif. Man.", value: me.signed(a.mod_man), "id": "met11"},
            // {x: (delx * 2) + 0.25, y: 2.0, label: "Modif DOMA", value: me.signed(a.mod_dmg), "id": "met12"}
        ]
        _.forEach(metrics, (e) => {
            me.drawSmallNumericBlock(me.artefatto, e.x, e.y, e.label, e.value)
        })
        let stack_y = 6.5
        let text_metrics = [
            {x: 0.25, y: stack_y, label: "Apparence", value: a.glance, id: "att1"},
            // {x: 0.25, y: stack_y, label: "Possesseur", value: a.owner, id: "att2"},
            // {x: 0.25, y: stack_y, label: "Matériaux", value: a.materials, id: "att3"},
            // {x: 0.25, y: stack_y, label: "Créateur", value: a.creator, id: "att4"},
            {x: 0.25, y: stack_y, label: "Description", value: a.description, id: "att2"},
            {x: 0.25, y: stack_y, label: "Règles", value: a.rules, id: "att3"},
            {x: 0.25, y: stack_y, label: "Notes", value: a.notes, id: "att4"}
        ]

        _.forEach(text_metrics, (e) => {
            me.drawLongTextBlock(me.artefatto, e.x, e.y, e.label, e.value, e.id, e.edit_field)
        })

        let wrap_width = 9.5 * me.step
        let cnts = [0]
        let blocks = [1,2,3,4]
        let bulks = [0]
        let bo = 0
        _.forEach(blocks,(v,k)=> {
            let lc = me.superwrap(`#att${v}`, wrap_width) + 1
            cnts.push(lc)
            bo += lc+1
            bulks.push(bo)
            d3.select(`#att${v}_rect`).attr("height", cnts[k] * lh)
            d3.select(`#att${v}_grp`)
                .attr("transform", "translate(" + (0.25 * me.step) + "," + (0.5 * me.step * stack_y+(bulks[k]*lh)) + ")")
        })
        // Gemmes
        let x_pos = 0.5*me.step
        let y_pos = (19-(a.all_gems.length*2))*me.step

        _.forEach(a.all_gems, (e,k) => {
            let offset_x = 0.25 * me.step
            let offset_y = (k*2.0)  * me.step
            let ggrp = me.artefatto.append("g")
                .attr("class","gem")
                .attr("transform", "translate(" + (x_pos+offset_x) + "," + (y_pos+offset_y) + ")");
            ggrp.append("rect")
                .attrs({"width": me.step*12, "height": 0.05 * me.step, "rx": 0.05 * me.step, "ry": 0.05 * me.step})
                .styles({"fill": "#C0C0C0", "stroke-width": "1pt", "stroke": "none"})
            ggrp.append("circle")
                .attrs({"r": 0.6 * me.step})
                .styles({"fill": "#F0F0F0", "stroke-width": "2pt", "stroke": "#808080"})
            ggrp.append('text')
                .attrs({ "dy": "6pt"})
                .styles({
                    "fill": "#101010",
                    "stroke": "#404040",
                    "stroke-width": "0.5pt",
                    "font-family": "Khand",
                    "font-size": "16pt",
                    "text-anchor": "middle"
                })
                .text(k+1)
            ggrp.append('text')
                .attrs({ "x":0.75*me.step,"y":-0.45*me.step,"dy": "3pt"})
                .styles({
                    "fill": "#101010",
                    "stroke": "#404040",
                    "stroke-width": "0.5pt",
                    "font-family": "Fira Condensed",
                    "font-size": "8pt",
                    "text-anchor": "start"
                })
                .text(e.name)
            console.log('scales',e.all_scales)
            // Ecailles par Gemmes
            _.forEach(e.all_scales, (f,l)=> {
                console.log(l)
                let sgrp = ggrp.append("g")
                    .attr("class","scale")
                    .attr("transform", "translate(" + ((1.05+l*4.5)*me.step) + "," + (0.15*me.step) + ")")
                sgrp.append("rect")
                    .attrs({"width": me.step*4, "height": 1 * me.step, "rx": 0.2 * me.step, "ry": 0.2 * me.step})
                    .styles({"fill": "none", "stroke-width": "1pt", "stroke": "#303030"})
                sgrp.append("circle")
                    .attrs({"r": 0.40 * me.step})
                    .styles({"fill": "white", "stroke-width": "1pt", "stroke": "#101010"})
                sgrp.append("image")
                    .attr("xlink:href", "static/main/svg/2026/" + f.type_code.toLowerCase() + ".svg")
                    .attrs({"x":-0.375*me.step,"y":-0.375*me.step})
                    // .styles({'width':(me.step*0.5) + "pt"})
                // sgrp.append('text')
                //     .attrs({"x":0.25*me.step,"y":0.65*me.step,"dy": "6pt"})
                //     .styles({
                //         "fill": "#101010",
                //         "stroke": "#404040",
                //         "stroke-width": "0.5pt",
                //         "font-family": "Khand",
                //         "font-size": "16pt",
                //         "text-anchor": "middle"
                //     })
                //     .text(f.type_code)
                sgrp.append('text')
                    .attrs({"x":0.5*me.step,"y":0.2*me.step,"dy": "3pt"})
                    .styles({
                        "fill": "#101010",
                        "stroke": "#404040",
                        "stroke-width": "0.5pt",
                        "font-family": "Fira Condensed",
                        "font-size": "8pt",
                        "dy": "10pt",
                        "text-anchor": "start"
                    })
                    .text(f.effect)
                    .append('tspan')
                        .attrs({"x":0.5*me.step,"dy": "10pt"})
                        .text("Taille: "+f.size_str+" (code: "+f.code+")")
                    .append('tspan')
                        .attrs({"x":0.5*me.step,"dy": "10pt"})
                        .text(f.type_str)
            })
        })


        me.dragonadeSignature(.75, 20, a.rid, "Fiche d'Artefact: " + a.name)
    }

    drawScale(tgt, x, y, scale) {
        let me = this
        let sc = tgt.append('g')
            .attr('class', "scale")
        let icon = sc.append('g')
            .attr('class', 'icon')
            .attr('transform', 'translate(' + (x) + ',' + (y) + ')')
        icon.append("image")
            .attr('transform', 'translate(' + (-33) + ',' + (-36) + ')')
            .attr("xlink:href", "static/main/svg/2026/" + scale + ".svg")
            .style('width', (me.step) + "pt")
        // icon.append("circle")
        //     .attr("r","1pt")
        //     .styles({"stroke-width":"1pt","stroke":"none","fill":"red"})
    }

    perform(code) {
        super.perform();
        let me = this;
        me.init();
        me.code = code;
        me.fileprefix = "artefact"
        me.filename = me.rid
        me.drawBack();
        me.drawAppartus();
        me.zoomActivate();
    }

    postFetch() {
        super.postFetch()
        let me = this
        me.fetched = true
        me.drawBack()
        me.drawAppartus()
        me.zoomActivate()
    }

    goBack() {
        super.goBack()
        $("#svg_area").remove()
    }

    handle(code) {
        super.handle()
        let me = this
        me.code = code
        me.fileprefix = "artefatto"
        me.filename = me.code
        me.page = 0
        $("<div id='svg_area'></div>").insertBefore('.zlist_container')
        me.init()
        me.fetch("artefatto", code)

    }


}