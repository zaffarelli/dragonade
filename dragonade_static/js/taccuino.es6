class Taccuino extends Modulo {
    constructor(co, config) {
        super(co, config);
        this.name = "Taccuino"
        this.parent = "#svg_area"
        this.fetched = false
    }

    init() {
        super.init()
        let me = this
        me.version = "1.0.0"
        me.supertitle = ""
        me.fontSize = 14
        // Drawing Size
        me.width = me.step * 21.0
        me.height = me.step * 29.7
        me.per_col = 2
        me.per_row = me.per_col
        me.margin = 0.05
        me.header_size = 1
        me.cardw = (21.0 - me.margin*2)/me.per_row
        me.cardh = (29.7 - me.margin*2 - me.header_size)/me.per_col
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

    drawStregoneria() {
        let me = this;
        let s = {}
        me.klass = "Stregoneria"
        me.category = "viaggiatore_spells"
        s = me.datum.payload
        me.filename = s.rid
        let ox = 1, oy = 2
        // Statistics
        me.stregoneria = me.back.append("g")
            .attr("transform", "translate(" + (me.margin)*me.step +"," + (me.margin+me.header_size)*me.step + ")")
        if (s.spells.length == 0) {
            me.stregoneria.append('text')
                .attrs({"x": me.step * (ox + me.margin), "y": (oy + me.margin) * me.step})
                .styles({"font-family": me.titleFont, "font-size": me.fontSize + "pt", "text-anchor": "start"})
                .text("Pas de sortilèges pour " + s.name)
        } else {
            let spells = s.spells.split(" ")
            _.forEach(spells, (v, k) => {
                console.log(k,me.page*me.per_col*me.per_row,(me.page+1)*me.per_col*me.per_row)
                if ((k < me.page*me.per_col*me.per_row)||(k >= (me.page+1)*me.per_col*me.per_row)) return;
                let cardw = me.cardw
                let cardh = me.cardh
                let l = k % (me.per_row*me.per_col)
                let posx = ((l % me.per_row) * cardw)
                let posy = Math.round(((l - 1) / me.per_col)) * cardh
                let incant = me.stregoneria.append('g')
                    .attr("id", `incant_${k}`)
                // .attr('transform',`translate(,${posx*me.step},${posy*me.step})`)
                incant.append('rect')
                    .attr("class", `incantisimo_card`)
                    .attr("id", `card_${k}`)
                    .attrs({
                        "x": posx * me.step,
                        "y": posy * me.step,
                        "rx": me.step * 0.1,
                        "ry": me.step * 0.1,
                        "width": cardw * me.step,
                        "height": cardh * me.step
                    })
                    .style("fill", "#c0c0c0")
                    .style("stroke", "white")
                    .style("stroke-width", "1pt")
                incant.append('rect')
                    .attr("id", `rect_${k}`)
                    .attrs({
                        "x": (posx+me.margin) * me.step,
                        "y": (posy+me.margin) * me.step,
                        "rx": me.step * (me.margin),
                        "ry": me.step * (me.margin),
                        "width": (cardw-(me.margin*2)) * me.step,
                        "height": (cardh-(me.margin*2)) * me.step
                    })
                    .style("fill", "white")
                    .style("stroke", "black")
                    .style("stroke-width", "3pt")
                // Name
                incant.append('text')
                    .attrs({"x": posx * me.step + 0.25 * me.step, "y": (posy+0.15) * me.step + 0.45 * me.step})
                    .styles({"font-family": me.titleFont, "font-size": me.fontSize + "pt", "text-anchor": "start", "stroke":"#808080", "stroke-width":0.5})
                    .text(`${s.spells_details[k].name}`)
                incant.append('text')
                    .attrs({"x": (posx + cardw) * me.step - 0.25 * me.step, "y": (posy+0.15) * me.step + 0.45 * me.step})
                    .styles({"font-family": me.titleFont, "font-size": me.fontSize + "pt", "text-anchor": "end", "stroke":"#808080", "stroke-width":0.5})
                    .text(`${s.spells_details[k].power}`)
                // Basic Metrics
                let delx = 3.35
                let field_width = 3.25
                let metrics = [
                    {"x": (delx * 0),"y": 0,"label": "Difficulté","value": `${s.spells_details[k].difficulty_str} (${s.spells_details[k].difficulty_val})`},
                    {"x": (delx * 0),"y": 0.5, "label": "PdR", "value": s.spells_details[k].dps},
                    {"x": (delx * 0),"y": 1, "label": "Durée", "value": s.spells_details[k].duration_str},
                    {"x": (delx * 1),"y": 0,"label": "Résistance","value": s.spells_details[k].resistance},
                    {"x": (delx * 1),"y": 0.5,"label": "Temps Inc.","value": s.spells_details[k].ti_str},
                    {"x": (delx * 1),"y": 1,"label": "Zone/Taille","value": s.spells_details[k].area_str,},
                    {"x": (delx * 2),"y": 0, "label": "Portée", "value": s.spells_details[k].range_str},
                    {"x": (delx * 2),"y": 0.5,"label": "Songe","value": s.spells_details[k].songe},
                    {"x": (delx * 2),"y": 1,"label": "Pentacle","value": s.spells_details[k].pentacle_code},
                    {"x": (delx * 0),"y": 1.5, "label": "Voie", "value": s.spells_details[k].path},
                    {"x": (delx * 1),"y": 1.5,"label": "Catégorie","value": s.spells_details[k].category},
                    {"x": (delx * 2),"y": 1.5,"label": "Puissance","value": s.spells_details[k].power},
                ]
                _.forEach(metrics, (e) => {
                    me.drawTinyNumericBlock(incant, e.x + posx + 0.1, e.y + posy + 1.1, e.label, e.value, field_width)
                })
                // Texts fields
                let text_metrics = [
                    {"label": "Jet", "value": "Rêve + " + s.spells_details[k].roll},
                    {"label": "Description", "value": s.spells_details[k].description},
                    {"label": "Notes", "value": s.spells_details[k].composantes},
                ]
                let stack = 3.25
                let fontratio = 0.39
                let fz = me.fontSize * fontratio*2
                let lh = fontratio * me.step
                let ww = (me.cardw-me.margin*15) * me.step
                let lines = 0
                _.forEach(text_metrics, (w)=> {
                    lines = me.appendText(w['label'].toUpperCase(), w['value'], (posx + 0.35) * me.step, (posy + stack) * me.step + lines*lh, ww, incant, fz)
                })

                // Emplacements des charges
                let basex = 0.25 + posx
                let basey = 13.0 + posy
                let chup = 1.25
                _.forEach([
                    {"code": "tm", "name": "terre", "charge": "ground_charge"},
                    {"code": "sd", "name": "signe", "charge": "hour_charge"},
                    {"code": "cd", "name": "consistance", "charge": "consistency_charge"},
                    {"code": "ed", "name": "emanation", "charge": "emanation_charge"},
                    {"code": "ld", "name": "élément", "charge": "elemental_charge"},
                ], (e, i) => {
                    me.spot_g = incant.append("g")
                        .attr("id", e.code + "_spot_" + s.spells_details[k].rid)
                    me.spot_g.append("circle")
                        .attrs({"cx": (basex + 0.65 + (i * 1.5)) * me.step, "cy": (basey + 0.25) * me.step, "r": 0.65 * me.step})
                        .styles({"fill": "white", "stroke-width": "1pt", "stroke": "black", "stroke-dasharray": "1 3"})
                    if (s.spells_details[k][e.charge]) {
                        d3.select("#" + e.code + "_spot_" + s.spells_details[k].rid).append("image")
                            .attr("class", "relinkable")
                            .attr("xlink:href", "static/main/svg/2026/" + e.code + "_" + s.spells_details[k][e.charge] + ".svg")
                            .attr("width", me.step * 1)
                            .attr("height", me.step * 1)
                            .attr("x", (basex + 0.15 + (i * 1.5)) * me.step)
                            .attr("y", (basey - 0.25) * me.step)
                    }
                })
            })
        }
        // Signature
        me.dragonadeLargeSignature(0.25, 0.25, s.rid, s.name+" - Fiches de Sortilèges")
    }


    drawArtefacts() {
        let me = this;
        let s = {}
        me.klass = "Artefatto"
        s = me.datum.payload
        me.filename = s.rid
        me.category = "viaggiatore_artefatti"
        let ox = 1, oy = 2
        // Statistics
        me.stregoneria = me.back.append("g")
            .attr("transform", "translate(" + (me.margin)*me.step +"," + (me.margin+me.header_size)*me.step + ")")
        // me.stregoneria.append('rect')
        //     .attr("class", "main_rect")
        //     .attrs({"x": 0, "y": 0, "width": (me.width - me.step * 2), "height": me.height - me.step * 3})
        //     .style("fill", "white")
        //     .style("stroke", "black")
        //     .style("stroke-dasharray", "1 2")
        //     .style("stroke-width", "1pt")
        if (s.artefatti.length == 0) {
            me.stregoneria.append('text')
                .attrs({"x": me.step * (ox + me.margin), "y": (oy + me.margin) * me.step})
                .styles({"font-family": me.titleFont, "font-size": me.fontSize + "pt", "text-anchor": "start"})
                .text("Pas d'artefacts pour " + s.name)
        } else {
            let artefatti = s.artefatti.split(" ")
            _.forEach(artefatti, (v, k) => {
                console.log(k,me.page*me.per_col*me.per_row,(me.page+1)*me.per_col*me.per_row)
                if ((k < me.page*me.per_col*me.per_row)||(k >= (me.page+1)*me.per_col*me.per_row)) return;
                let cardw = me.cardw
                let cardh = me.cardh
                let l = k % (me.per_row*me.per_col)
                let posx = ((l % me.per_row) * cardw)
                let posy = Math.round(((l - 1) / me.per_col)) * cardh
                let incant = me.stregoneria.append('g')
                    .attr("id", `incant_${k}`)
                incant.append('rect')
                    .attr("class", `incantisimo_card`)
                    .attr("id", `card_${k}`)
                    .attrs({
                        "x": posx * me.step,
                        "y": posy * me.step,
                        "rx": me.step * 0.1,
                        "ry": me.step * 0.1,
                        "width": cardw * me.step,
                        "height": cardh * me.step
                    })
                    .style("fill", "#c0c0c0")
                    .style("stroke", "white")
                    .style("stroke-width", "5pt")
                incant.append('rect')
                    .attr("id", `rect_${k}`)
                    .attrs({
                        "x": posx * me.step + me.step * 0.1,
                        "y": posy * me.step + me.step * 0.1,
                        "rx": me.step * 0.1,
                        "ry": me.step * 0.1,
                        "width": cardw * me.step - me.step * 0.2,
                        "height": cardh * me.step - me.step * 0.2
                    })
                    .style("fill", "white")
                    .style("stroke", "black")
                    .style("stroke-width", "2pt")
                // Name
                incant.append('text')
                    .attrs({"x": posx * me.step + 0.25 * me.step, "y": (posy+0.15) * me.step + 0.45 * me.step})
                    .styles({"font-family": me.titleFont, "font-size": me.fontSize + "pt", "text-anchor": "start", "stroke":"#808080", "stroke-width":0.5})
                    .text(`${s.artefatti_details[k].name}`)
                incant.append('text')
                    .attrs({"x": (posx + cardw) * me.step - 0.25 * me.step, "y": (posy+0.15) * me.step + 0.45 * me.step})
                    .styles({"font-family": me.titleFont, "font-size": me.fontSize + "pt", "text-anchor": "end", "stroke":"#808080", "stroke-width":0.5})
                    .text(`${s.artefatti_details[k].power}`)
                // Basic Metrics
                let delx = 3.35
                let field_width = 3.25

                let metrics = [
                    {"x": (delx * 0),"y": 0,"label": "Catégorie","value": s.artefatti_details[k].category_str},
                    {"x": (delx * 1), "y": 0, "label": "Période", "value": s.artefatti_details[k].period_str},
                    {"x": (delx * 2), "y": 0, "label": "PdR", "value": s.artefatti_details[k].pdr},

                    {"x": (delx * 0), "y": 0.5, "label": "Maîtrise", "value": s.artefatti_details[k].mastery},
                    {"x": (delx * 1), "y": 0.5, "label": "Puissance", "value": s.artefatti_details[k].power},
                    {"x": (delx * 2), "y": 0.5, "label": "Prix", "value": s.artefatti_details[k].price}
                ]
                _.forEach(metrics, (e) => {
                    me.drawTinyNumericBlock(incant, e.x + posx + 0.1, e.y + posy + 1.1, e.label, e.value, field_width)
                })
                // Texts fields
                let text_metrics = [
                    {"label": "Résumé", "value": s.artefatti_details[k].glance},
                    {"label": "Description", "value": s.artefatti_details[k].description},
                    {"label": "Règles", "value": s.artefatti_details[k].rules},
                    {"label": "Notes", "value": s.artefatti_details[k].notes},
                ]
                let stack = 2.25
                let fontratio = 0.39
                let fz = me.fontSize * fontratio*2
                let lh = .31*me.step
                let ww = (me.cardw-me.margin*15) * me.step
                let lines = 0
                _.forEach(text_metrics, (w)=> {
                    lines += me.appendText(w['label'].toUpperCase(), w['value'], (posx + 0.35) * me.step, (posy + stack) * me.step + lines*lh, ww, incant, fz)
                    console.debug(w["label"],(posy + stack) * me.step + lines*lh)
                })
                // let artefatti_cnt = 0
                // console.log(s.artefatti_details[k])
                // if (s.artefatti_details[k].hasOwnProperty("all_gems")){
                //     artefatti_cnt = s.artefatti_details[k].all_gems.length
                // }
                // let x_pos = 0.5*me.step
                // let y_pos = (19-(s.artefatti_details[k]['all_gems'].length*2))*me.step
                // _.forEach(s.artefatti_details[k]['all_gems'], (e,k) => {
                //     let offset_x = 0.25 * me.step
                //     let offset_y = (k*2.0)  * me.step
                //     let ggrp = me.artefatto.append("g")
                //         .attr("class","gem")
                //         .attr("transform", "translate(" + (x_pos+offset_x) + "," + (y_pos+offset_y) + ")");
                //     ggrp.append("rect")
                //         .attrs({"width": me.step*12, "height": 0.05 * me.step, "rx": 0.05 * me.step, "ry": 0.05 * me.step})
                //         .styles({"fill": "#C0C0C0", "stroke-width": "1pt", "stroke": "none"})
                //     ggrp.append("circle")
                //         .attrs({"r": 0.6 * me.step})
                //         .styles({"fill": "#F0F0F0", "stroke-width": "2pt", "stroke": "#808080"})
                //     ggrp.append('text')
                //         .attrs({ "dy": "6pt"})
                //         .styles({
                //             "fill": "#101010",
                //             "stroke": "#404040",
                //             "stroke-width": "0.5pt",
                //             "font-family": "Khand",
                //             "font-size": "16pt",
                //             "text-anchor": "middle"
                //         })
                //         .text(k+1)
                //     ggrp.append('text')
                //         .attrs({ "x":0.75*me.step,"y":-0.45*me.step,"dy": "3pt"})
                //         .styles({
                //             "fill": "#101010",
                //             "stroke": "#404040",
                //             "stroke-width": "0.5pt",
                //             "font-family": "Fira Condensed",
                //             "font-size": "8pt",
                //             "text-anchor": "start"
                //         })
                //         .text(e.name)
                //     console.log('scales',e.all_scales)
                //     // Ecailles par Gemmes
                //     _.forEach(e.all_scales, (f,l)=> {
                //         console.log(l)
                //         let sgrp = ggrp.append("g")
                //             .attr("class","scale")
                //             .attr("transform", "translate(" + ((1.05+l*4.5)*me.step) + "," + (0.15*me.step) + ")")
                //         sgrp.append("rect")
                //             .attrs({"width": me.step*4, "height": 1 * me.step, "rx": 0.2 * me.step, "ry": 0.2 * me.step})
                //             .styles({"fill": "none", "stroke-width": "1pt", "stroke": "#303030"})
                //         sgrp.append("circle")
                //             .attrs({"r": 0.40 * me.step})
                //             .styles({"fill": "white", "stroke-width": "1pt", "stroke": "#101010"})
                //         sgrp.append("image")
                //             .attr("xlink:href", "static/main/svg/2026/" + f.type_code.toLowerCase() + ".svg")
                //             .attrs({"x":-0.375*me.step,"y":-0.375*me.step})
                //             // .styles({'width':(me.step*0.5) + "pt"})
                //         // sgrp.append('text')
                //         //     .attrs({"x":0.25*me.step,"y":0.65*me.step,"dy": "6pt"})
                //         //     .styles({
                //         //         "fill": "#101010",
                //         //         "stroke": "#404040",
                //         //         "stroke-width": "0.5pt",
                //         //         "font-family": "Khand",
                //         //         "font-size": "16pt",
                //         //         "text-anchor": "middle"
                //         //     })
                //         //     .text(f.type_code)
                //         sgrp.append('text')
                //             .attrs({"x":0.5*me.step,"y":0.2*me.step,"dy": "3pt"})
                //             .styles({
                //                 "fill": "#101010",
                //                 "stroke": "#404040",
                //                 "stroke-width": "0.5pt",
                //                 "font-family": "Fira Condensed",
                //                 "font-size": "8pt",
                //                 "dy": "10pt",
                //                 "text-anchor": "start"
                //             })
                //             .text(f.effect)
                //             .append('tspan')
                //                 .attrs({"x":0.5*me.step,"dy": "10pt"})
                //                 .text("Taille: "+f.size_str+" (code: "+f.code+")")
                //             .append('tspan')
                //                 .attrs({"x":0.5*me.step,"dy": "10pt"})
                //                 .text(f.type_str)
                //     })
                // })




            })


        }
        // Signature
        me.dragonadeLargeSignature(0.25, 0.25, s.rid, s.name+" - Artefacts Draconiques")
    }


    // showbb(tgt,k) {
    //     let me = this
    //     let item = d3.select(tgt+"_rect")
    //     let bb = item.node().getBoundingClientRect()
    //     item.append("rect")
    //         .attr("class", "bb")
    //         .attrs({"x": 0, "y": 0, "width": bb.width, "height": bb.height})
    //         .styles({"fill": "#a020202f", "stroke": "#a02020", "stroke-width": "1pt"})
    // }


    edit(model, id) {
        let data = super.edit(model, id)
        let me = this
        console.log(`[${me.name}] is ready to edit [${model}::${id}] !`)
        $.ajax({
            url: 'ajax/edit',
            method: 'POST',
            headers: {
                'Accept': 'application/json',
                'Content-Type': 'application/x-www-form-urlencoded'
            },
            data: {
                "id": id,
                "model": model,
            },
            dataType: 'json',
            success: function (answer) {
                me.datum = {}
                me.datum['id'] = answer['id']
                me.datum['type'] = answer['type']
                me.datum['payload'] = answer['payload']
                $("<div id='svg_area'></div>").insertBefore('.zlist_container')
                // console.log(answer.html)
                $('#svg_area').html(answer.html)
                $('.roster').removeClass("hidden")
                me.postEdit()
                me.co.registerActions()
            },
            error: function (answer) {
                console.error('Error... ' + answer)
                me.co.registerActions()
            },
        })
        return data
    }

    randomize(model, id) {
        let data = super.edit(model, id)
        let me = this
        console.log(`[${me.name}] is ready to edit [${model}::${id}] !`)
        $.ajax({
            url: 'ajax/randomize',
            method: 'POST',
            headers: {
                'Accept': 'application/json',
                'Content-Type': 'application/x-www-form-urlencoded'
            },
            data: {
                "id": id,
                "model": model,
            },
            dataType: 'json',
            success: function (answer) {
                me.datum = {}
                me.datum['id'] = answer['id']
                me.datum['type'] = answer['type']
                me.datum['payload'] = answer['payload']
                $("<div id='svg_area'></div>").insertBefore('.zlist_container')
                console.log(answer.html)
                $('#svg_area').html(answer.html)
                $('.roster').removeClass("hidden")
                me.postEdit()
                me.co.registerActions()
            },
            error: function (answer) {
                console.error('Error... ' + answer)
                me.co.registerActions()
            },
        })
        return data
    }

    postFetch() {
        super.postFetch()
        let me = this
        me.fetched = true
        switch (me.fileprefix) {
            case "spells":
                me.prepareSpells()
                me.drawBack()
                me.drawStregoneria()
                break;
            case "artefatti":
                me.prepareArtefatti()
                me.drawBack()
                me.drawArtefacts()
                break;
            default:
                console.warn("Post Fetch: Nothing to do with "+me.fileprefix)
                break

        }
        me.zoomActivate()
    }

    goBack() {
        super.goBack()
        $("#svg_area").remove()
    }

    prepareSpells(){
        let me = this
        let spells = me.datum.payload.spells.split(" ")
        me.pages_count = Math.ceil(spells.length / (me.per_row*me.per_col))
    }

    prepareArtefatti(){
        let me = this
        let artefatti = me.datum.payload.artefatti.split(" ")
        me.pages_count = Math.ceil(artefatti.length / (me.per_row*me.per_col))
    }


    handleSpells(code) {
        super.handleSpells()
        let me = this
        me.code = code
        me.model = "viaggiatore"
        me.page = 0
        me.fileprefix = "spells"
        me.filename = me.code
        $("<div id='svg_area'></div>").insertBefore('.zlist_container')
        me.init()
        me.fetch(me.model, code)

    }

    handleArtefacts(code) {
        super.handleArtefacts()
        let me = this
        me.code = code
        me.page = 0
        me.model = "viaggiatore"
        me.fileprefix = "artefatti"
        me.filename = me.code
        $("<div id='svg_area'></div>").insertBefore('.zlist_container')
        me.init()
        me.fetch("viaggiatore", code)
    }


}