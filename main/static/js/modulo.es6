class Modulo {
    constructor(co, config) {
        this.filename = 'test.svg'
        this.co = co;
        this.config = config;
        this.name = "Modulo";
        this.baseFont = "Fira Sans"
        this.altFont = "Fira Sans Condensed"
        this.titleFont = "Khand"
        this.category = ""
        this.datum = {}
    }



    drawPrint() {
        let me = this;
        let offsetx = 0 //me.step //((me.w - 3 * me.step) / 2) / me.step;
        let offsety = 3
        let click_1 = (e, d) => {
            e.stopPropagation()
            e.preventDefault()
            me.saveSVG();
        }
        let click_2 = (e, d) => {
            e.stopPropagation()
            e.preventDefault()
            me.createPDF();
        }
        // let click_3 = (e, d) => {
        //     me.edit();
        // }
        let click_4 = (e, d) => {
            e.stopPropagation()
            e.preventDefault()
            me.goBack();
        }
        let click_5 = (e) => {
            //me.changePage();
            e.stopPropagation()
            e.preventDefault()
            let id = e.target.id.split("__")[0]
            let page = $("#"+id).attr("page")
            console.log(me.category)
            me.page = parseInt(page)
            me.init()
            me.fetch(me.model, me.code)
            //me.postFetch()
            // switch(me.category){
            //     case "viaggiatore_spells":
            //         me.drawBack()
            //         me.drawStregoneria()
            //         break
            //     default:
            //         console.warn("Don't know how to handle "+me.category)
            //         break
            // }
        }
        let localfont = me.step/4



        let buttons = [
            {"id": "btn1", "label": "Sauver en SVG", "x": offsetx, "y": offsety, "click_action": click_1, "page":-1},
            {"id": "btn2", "label": "Sauver en PDF", "x": offsetx, "y": offsety +1 , "click_action": click_2, "page":-1},
            // {"id": "btn3", "label": "Editer", "x": offsetx, "y": offsety +2, "click_action": click_3},
            {"id": "btn3", "label": "Retour", "x": offsetx, "y": offsety +2, "click_action": click_4, "page":-1}
        ]

        _.forEach(new Array(me.pages_count), (w,k)=>{
            buttons.push({"id": "btn"+(4+k), "label": "Page "+(k+1), "x": offsetx, "y": offsety +3+k, "click_action": click_5, "page":k})
        })
        me.all_buttons = me.vis.append("g")
            .attr("class", "do_not_print")
            .attr("id", "all_buttons")
            .attr("transform", `translate(${me.ox * me.step},${me.oy * me.step})`)
        _.forEach(buttons, (v, k) => {
            let btn = me.all_buttons.append("g")
                .attr("id", v.id)
                .on("click", v.click_action)
                .attr('page', v.page)
            btn.append("rect")
                .attr("id", v.id+"__rect")
                .attr("class", "do_not_print")
                .attr("x", (v.x) * me.step)
                .attr("y", (v.y) * me.step)
                .attr("ry", "3pt")
                .attr("rx", "3pt")
                .attr("width", me.step * 4)
                .attr("height", me.step * 0.8)
                .attr('opacity', 1)
                .style('stroke-width', '1pt')
                .style('stroke', '#101010')
                .style('fill', '#606060')
            btn.append("text")
                .attr("id", v.id+"__text")
                .attr("class", "do_not_print")
                .attr("x", (v.x + 2.0) * me.step)
                .attr("y", (v.y) * me.step)
                .attr("dy", me.step / 2)
                .attr('opacity', 1)
                .style('stroke-width', '0.25pt')
                .style('stroke', '#808080')
                .style('fill', '#FFFFFF')
                .style("text-anchor", "middle")
                .style("font-size", localfont + "pt")
                .style("font-family", me.altFont)
                .text(v.label)
            ;
        });
    }

    zoomActivate() {
        let me = this;
        me.zoom = d3.zoom()
            .scaleExtent([0.5, 2])
            .on('zoom', function (event) {
                me.svg.attr('transform', event.transform)
            });
        me.vis.call(me.zoom);
    }


    createPath(str, u) {
        // Do not forget spaces between entities in str !!
        // Working example: str = "M 0,0 l 12,4 5,13 -5,0 -12,-17 z"
        // u is the scale unit. Try to link it to me.step
        let res = "";
        let items = str.split(" ")
        _.forEach(items, (item) => {
            if (item.includes(',')) {
                let vals = item.split(',')
                res += (vals[0] * u) + "," + (vals[1] * u) + " ";
            } else {
                res += item + " ";
            }
        });
        return res;
    }


    resizeEvent() {
        let me = this;
        console.log("ResizeEvent for " + me.name)
        let width = $(me.parent).width
        let height = $(me.parent).height
        //let boundingBox = document.querySelector("#svg_area").getBoundingClientRect();
        me.w = parseInt($(me.parent).css('width'))
        me.h = parseInt($(me.parent).css('height'))
        if (me.vis) {
            me.vis
                .attr("viewBox", "0 0 " + me.w + " " + me.h)
                .attr("width", me.w)
                .attr("height", me.h)

            me.svg.attr("transform", "translate(" + me.w / 2 + "," + me.h / 2 + ")")
        }
    }

    drawCross(x, y) {
        let me = this;
        let offset = 3;
        let cross = me.back.append('g')
            .attr('class', 'do_not_print')
        cross.append('line')
            .attr('x1', x)
            .attr('x2', x)
            .attr('y1', y - offset)
            .attr('y2', y + offset)
            .style('fill', 'transparent')
            .style('stroke', '#A02020')
            .style('stroke-width', '2pt')
        ;
        cross.append('line')
            .attr('x1', x - offset)
            .attr('x2', x + offset)
            .attr('y1', y)
            .attr('y2', y)
            .style('fill', '#A02020')
            .style('stroke', '#A02020')
            .style('stroke-width', '2pt')
        ;
        cross.append('text')
            .attr("x", x + offset * 5)
            .attr("y", y + offset * 5)
            .style("text-anchor", "middle")
            .style("font-family", me.altFont)
            .style("font-size", "6pt")
            .style("fill", "#A02020")
            .style("stroke", "#202020")
            .style("stroke-width", "0.25pt")
            .text(x + "/" + y)
        ;

    }

    action(type, str) {
        let me = this;
        console.log(`${me.name} Nothing to do with action on [${x}] for this module! Please override action(str) in child module.`);
    }


    init() {
        let me = this;
//         console.log(me.name+" Init");
        me.debug = false;
        me.step = 50;
        me.basefont = "Wellfleet";
        me.fontSize = me.step / 8
    }

    softLog(txt) {
        let me = this;
        me.co.softLog(me.name, txt);
    }

    hardLog(txt) {
        let me = this;
        me.co.hardLog(me.name, txt);
    }

    register() {
        let me = this;
        me.co.modules.push(me);
//         console.log(me.name+" Registered");
    }


    formatXml(xml) {
        let formatted = '';
        xml = xml.replace(/[\u00A0-\u2666]/g, function (c) {
            return '&#' + c.charCodeAt(0) + ';';
        })
        let reg = /(>)(<)(\/*)/g;
        /**/
        xml = xml.replace(reg, '$1\r\n$2$3');
        let pad = 0;
        jQuery.each(xml.split('\r\n'), function (index, node) {
            let indent = 0;
            if (node.match(/.+<\/\w[^>]*>$/)) {
                indent = 0;
            } else if (node.match(/^<\/\w/)) {
                if (pad != 0) {
                    pad -= 1;
                }
            } else if (node.match(/^<\w[^>]*[^\/]>.*$/)) {
                indent = 1;
            } else {
                indent = 0;
            }

            let padding = '';
            for (let i = 0; i < pad; i++) {
                padding += '  ';
            }

            formatted += padding + node + '\r\n';
            pad += indent;
        });

        return formatted;
    }

    saveSVG() {
        let me = this
        d3.select(me.parent + " svg").selectAll('.do_not_print').attr('opacity', 0);
        let base_svg = d3.select(me.parent + " svg").html();

        let flist = '<style>';
        for (let f of me.config['fontset']) {
            flist += '@import url("https://fonts.googleapis.com/css2?family=' + f + '");';
        }
        flist += '</style>';
        let lpage = "";
        let exportable_svg = '<?xml version="1.0" encoding="ISO-8859-1" ?> \
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN" "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd"> \
<svg class="fics_sheet" \
xmlns="http://www.w3.org/2000/svg" version="1.1" \
xmlns:xlink="http://www.w3.org/1999/xlink"> \
' + flist + base_svg + '</svg>';

        let fname = me.filename+"_"+me.page;
        let nuke = document.createElement("a");
        nuke.href = 'data:application/octet-stream;base64,' + btoa(me.formatXml(exportable_svg));
        nuke.setAttribute("download", fname);
        nuke.click();
        d3.select(me.parent + " svg").selectAll('.do_not_print').attr('opacity', 1);
        // me.svg.selectAll('.do_not_print').attr('opacity', 1);
    }

//     oldedit() {
//         let me = this;
//         let json_data = {
//             "category": this.category,
//             "item": this.filename
//         }
//         $.ajax({
//             url: 'ajax/edit/' + this.category + '/' + this.filename + '/',
//             type: 'GET',
// //             headers: {
// //                 'Accept': 'application/json',
// //                 'Content-Type': 'application/x-www-form-urlencoded'
// //             },
// //             data: json_data,
// //             dataType: 'json',
//             success: function (answer) {
//                 console.info(`Editing ${me.filename} ok...`)
//                 $("#overlay").html(answer)
//                 $("#overlay").removeClass("hidden")
//                 me.co.registerActions()
//             },
//             error: function (answer) {
//                 console.error(`Error editing ${me.filename} ...`);
//                 console.error(answer)
//                 me.co.registerActions()
//             }
//         });
//     }

    createPDF() {
        let me = this;
        me.svg.selectAll('.do_not_print').attr('opacity', 0);
        let base_svg = d3.select("#print_area").html();

        let flist = '<style>';
//         console.log(me.config['fontset']);
        for (let f of me.config['fontset']) {

            flist += '@import url("https://fonts.googleapis.com/css2?family=' + f + '");';
        }
        flist += '</style>';
        let exportable_svg = '<?xml version="1.0" encoding="UTF-8" ?> \
<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN" "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd"> \
<svg class="dragonade_paper" \
xmlns="http://www.w3.org/2000/svg" version="1.1" \
xmlns:xlink="http://www.w3.org/1999/xlink" width="' + me.width + '" height="' + me.height + '"> \
' + flist + base_svg + '</svg>';


//         lpage = "_" + (me.page + 1);

        let svg_name = me.fileprefix + "__" + me.filename+"_"+me.page + ".svg"
        let pdf_name = me.fileprefix + "__" + me.filename+"_"+me.page + ".pdf"
        let sheet_data = {
            'pdf_name': pdf_name,
            'svg_name': svg_name,
            'svg': exportable_svg,
            'category': me.category
        }
        me.svg.selectAll('.do_not_print').attr('opacity', 1);
        $.ajax({
            url: 'ajax/svg2pdf/' + me.filename + '/',
            type: 'POST',
            headers: {
                'Accept': 'application/json',
                'Content-Type': 'application/x-www-form-urlencoded'
            },
            data: sheet_data,
            dataType: 'json',
            success: function (answer) {
                console.warn("PDF generated for [" + me.filename + "]...")
            },
            error: function (answer) {
                console.error('Error generating the PDF...');
                console.error(answer);
            }
        });
    }

    drawLongTextBlock(tgt, x, y, label, value, id, edit_field = "") {
        let me = this;
        let label_attrs = {
            "width": me.step * 2,
            "height": me.step * 0.5,
            "rx": me.step * 0.1,
            "ry": me.step * 0.1
        }
        let value_attrs = {
            "width": me.step * 9.25,
            "height": me.step * 0.75,
            "rx": me.step * 0.1,
            "ry": me.step * 0.1
        }
        console.log("(*Edit_Field*) ", edit_field)
        me.drawBlock(tgt, x, y, label_attrs, value_attrs, label, value, id, edit_field)
    }

    drawTinyLongTextBlock(tgt, x, y, label, value, id, edit_field = "") {
        let me = this;
        let label_attrs = {
            "width": me.step * 1,
            "height": me.step * 0.4,
            "rx": me.step * 0.05,
            "ry": me.step * 0.05
        }
        let value_attrs = {
            "width": me.step * 4,
            "height": me.step * 0.75,
            "rx": me.step * 0.1,
            "ry": me.step * 0.1
        }
        // console.log("(*Edit_Field*) ", edit_field)
        me.drawTinyBlock(tgt, x, y, label_attrs, value_attrs, label, value, id, edit_field)
    }

    drawSmallNumericBlock(tgt, x, y, label, value, id, edit_field = "") {
        let me = this;
        let label_attrs = {
            "width": me.step * 2,
            "height": me.step * 0.4,
            "rx": me.step * 0.1,
            "ry": me.step * 0.1
        }
        let value_attrs = {
            "width": me.step * 1.4,
            "height": me.step * 0.4,
            "rx": me.step * 0.1,
            "ry": me.step * 0.1,
        }
        me.drawBlock(tgt, x, y, label_attrs, value_attrs, label, value, id, edit_field)
    }

    drawTinyNumericBlock(tgt, x, y, label, value, width) {
        let me = this;
        let label_attrs = {
            // "width": width*(1/3),
            // "height": me.step * 0.4,
            // "rx": me.step * 0.05,
            // "ry": me.step * 0.05,
            // "x": 0.25*me.step,
            // "y": me.step * (-0.4 / 2),
        }
        let value_attrs = {
            // "x": width,
            // "y": me.step * (-0.4 / 2),
            // "height": me.step * 0.4,
            // "rx": me.step * 0.05,
            // "ry": me.step * 0.05,
        }
        me.drawTinyBlock(tgt, x+0.1, y+0.1, label_attrs, value_attrs, label, value, width)
    }

    drawTinyBlock(tgt, x, y, label_attrs, value_attrs, label, value, width=1) {
        let me = this;
        let label_rect_attrs = {
            "x": 0,
            "y": -0.2 * me.step,
            "width": width * (1 / 3) * me.step,
            "height": me.step * 0.4,
            "rx": 0.05 * me.step,
            "ry": 0.05 * me.step,
        }
        let value_rect_attrs = {
            "x": (width * (1 / 3) + 0.04) * me.step,
            "y": -0.2 * me.step,
            "width": (width * (2 / 3) - +0.08) * me.step,
            "height": me.step * 0.4,
        }
        let label_text_attrs = {
            "x": 0.04 * me.step,
            "y": 0,
            "dy": ((me.fontSize / 5)) + "pt",
            // "width": width*(.4)*me.step,
        }
        let value_text_attrs = {
            "x": (width - 0.08) * me.step,
            "y": 0,
            "dy": ((me.fontSize / 5)) + "pt",
            // "width": (width*(.6)-0.08)*me.step,
        }
        let label_rect_styles = {
            "fill": "#F0F0F07f",
            "stroke": "black",
            "stroke-width": "0.5pt",
        }
        let value_rect_styles = {
            "fill": "none",
            "stroke": "#808008",
            "stroke-dasharray": "1 2",
            "stroke-width": "0.5pt",
        }

        let label_text_styles = {
            "font-family": me.baseFont,
            "font-size": me.fontSize * 0.51 + "pt",
            "text-anchor": "start",
            "fill": "black",
            "stroke": "black",
            "stroke-width": "0.25pt"
        }
        let value_text_styles = {
            "font-family": me.altFont,
            "font-size": me.fontSize * 0.66 + "pt",
            "text-anchor": "end",
            "fill": "black",
            "stroke": "#808080",
            "stroke-width": "0.25pt",

        }
        let grp = tgt.append('g')
            .attr("transform", "translate(" + (x) * me.step + "," + y * me.step + ")")
        if (me.debug){
            grp.append('circle')
                .attrs({"cx": 0, "cy": 0, "r": me.fontSize / 5 + "pt"})
                .styles({"fill": "red", "stroke": "darkred", "stroke-width": 0.5 + "pt"})
        }
        grp.append('rect')
            .attrs(label_rect_attrs)
            .styles(label_rect_styles)
        grp.append('rect')
            .attrs(value_rect_attrs)
            .styles(value_rect_styles)
        grp.append('text')
            .attrs(label_text_attrs)
            // .attrs(label_attrs)
            .styles(label_text_styles)
            .text(label)
        grp.append('text')
            .attrs(value_text_attrs)
            // .attrs(value_attrs)
            .styles(value_text_styles)
            .text(value)

    }



    drawBlock(tgt, x, y, label_attrs, value_attrs, label, value, id, edit_field = "") {
        let me = this;
        let label_styles = {
            "fill": edit_field == "" ? "#a0a0a0" : "#a0a0a0",
            "stroke": "black",
            "stroke-width": "0.5pt"
        }
        let value_styles = {
            "fill": "none",
            "stroke": "black",
            "stroke-width": "0pt"
        }
        let label_text_styles = {
            "font-family": me.baseFont,
            "font-size": me.fontSize + "pt",
            "text-anchor": "middle",
            "fill": "black",
            "stroke": "black",
            "stroke-width": "0.25pt"
        }
        let value_text_styles = {
            "font-family": me.altFont,
            "font-size": me.fontSize + "pt",
            "text-anchor": "start",
            "fill": "black",
            "stroke": "#808080",
            "stroke-width": "0.25pt",
        }
        let grp = tgt.append('g')
            .attr("id", id + "_grp")
            .attr("transform", "translate(" + x * me.step + "," + y * me.step + ")")
        grp.append('rect')
            .attrs({"x": 0, "y": me.step * (-0.4 / 2)})
            .attrs(label_attrs)
            .styles(label_styles)
        grp.append('rect')
            .attr("id", id + "_rect")
            .attrs({"x": me.step * (2.1), "y": me.step * (-0.4 / 2)})
            .attrs(value_attrs)
            .styles(value_styles)
        grp.append('text')
            .attrs({"x": 1 * me.step, "y": 0, "dy": me.fontSize / 3 + "pt"})
            .styles(label_text_styles)
            .text(label)
        grp.append('text')
            .attr("class", "longwrap")
            .attr("id", id)
            .attr("x", me.step * 2.25)
            .attr("y", me.step * 0.1)
            .styles(value_text_styles)
            .text(value)
        if (me.debug == true) {
            grp.append('circle')
                .attrs({"cx": 0, "cy": 0, "r": me.fontSize / 3 + "pt"})
                .styles({"fill": "red", "stroke": "darkred", "stroke-width": 0.5 + "pt"})
        }
    }

    dragonadeSignature(ox, oy, id, txt) {
        let me = this
        let now = new Date()
        me.signature = me.back.append("g")
        me.back.append("g")
            .attr("id", "signature_spot_" + id)
        d3.select("#signature_spot_" + id).append("image")
            .attr("class", "relinkable")
            .attr("xlink:href", "static/main/svg/2026/dragonade.svg")
            .attr("width", 2.3 * me.step)
            .attr("height", .6 * me.step)
            .attr("x", ox * me.step)
            .attr("y", oy * me.step)
        me.signature.append("text")
            .attrs({"x": (ox + 2.5) * me.step, "y": (oy + .4) * me.step})
            .styles({"font-family": me.baseFont, "text-anchor": "start", "font-size": "8pt"})
            .text(txt + " [" + now.toLocaleDateString() + " " + now.toLocaleTimeString() + "]")

    }

    dragonadeLargeSignature(ox, oy, id, txt) {
        let me = this
        let now = new Date()
        me.signature = me.back.append("g")
        me.back.append("g")
            .attr("id", "signature_spot_" + id)
        d3.select("#signature_spot_" + id).append("image")
            .attr("class", "relinkable")
            .attr("xlink:href", "static/main/svg/2026/dragonade.svg")
            .attr("width", 2*2.3 * me.step)
            .attr("height", 2*.6 * me.step)
            .attr("x", 16.0 * me.step)
            .attr("y", (oy-0.25) * me.step)
        me.signature.append("text")
            .attrs({"x": (ox ) * me.step, "y": (oy + .4) * me.step})
            .styles({"font-family": me.titleFont, "text-anchor": "start", "font-size": "16pt"})
            .text(txt + " - [" + now.toLocaleDateString() + " " + now.toLocaleTimeString() + "] - Page "+(me.page+1)+"/"+me.pages_count+"")

    }

    // wrap(tgt, width) {
    //     let item = d3.select(tgt),
    //         words = item.text().split(/\s+/).reverse();
    //     let word,
    //         line = [],
    //         lineNumber = 0,
    //         lineHeight = 1.3, // ems
    //         dy = 0,
    //         ox = parseFloat(item.attr("x")),
    //         oy = parseFloat(item.attr("y")),
    //         tspan = item.text(null).append("tspan").attr("x", ox).attr("y", oy).attr("dy", dy + "em");
    //     while (word = words.pop()) {
    //         line.push(word);
    //         tspan.text(line.join(' '));
    //         if ((tspan.node().getComputedTextLength() >= width) || (word == "§")) {
    //             line.pop();
    //             tspan.text(line.join(" "));
    //             if (word == "§") {
    //                 line = []
    //             } else {
    //                 line = [word];
    //             }
    //             lineNumber += 1;
    //             tspan = item.append("tspan")
    //                 .attr("x", ox)
    //                 .attr("y", lineNumber * lineHeight + "em")
    //                 .attr("dy", 0)
    //                 .text(word + " ");
    //         }
    //     }
    //     return lineNumber
    // }


    superwrap(tgt, width) {
        let me = this
        console.log(tgt)
        let item = d3.select(tgt)
        let words = item.text().split(/\s+/).reverse()
        let word,
            line = [],
            lineNumber = 0,
            lineHeight = 1.3, // ems
            dy = 0,
            ox = parseFloat(item.attr("x")),
            oy = parseFloat(item.attr("y")),
            tspan = item.text(null).append("tspan").attr("x", ox).attr("y", oy).attr("dy", dy + "em");
        while (word = words.pop()) {
            line.push(word)
            tspan.text(line.join(' '))
            if ((tspan.node().getComputedTextLength() >= width) || (word == "§")) {
                line.pop()
                tspan.text(line.join(" "))
                if (word == "§") {
                    line = []
                } else {
                    line = [word]
                }
                lineNumber += 1
                tspan = item.append("tspan")
                    .attr("x", ox)
                    .attr("y", oy)
                    .attr("dy", lineNumber * lineHeight + "em")
                    .text(word + " ")            }
        }
        return lineNumber
    }

    paperX(x) {
        let me = this
        return x * me.localstep
    }

    paperY(y) {
        let me = this
        return y * me.localstep
    }

    drawBack() {
        let me = this;
        me.back = me.svg.append('g')
            .attr("class", "circlebacks")
            .append("g")
        // .attr("transform","translate("+(-me.step*21/2)+","+(-me.step*29.7/2)+")")
        ;
        me.back.append("rect")
            .attr("id", "pagerect")
            .attr("x", me.ox * me.step*0.01)
            .attr("y", me.oy * me.step*0.01)
            .attr("width", me.width-me.step*0.02)
            .attr("height", me.height-me.step*0.02)
            .style('stroke-width', '1pt')
            .style('stroke-dasharray', '')
            .style('stroke', 'white')
            .style('fill', 'white')
            //.attr('opacity', 0.75)
        ;
        me.drawPrint();
        if (me.debug == true) {
            me.xunits = 14;
            me.yunits = 20;

            let verticals = me.back.append('g')
                .attr('class', 'verticals do_not_print')
                .selectAll("g")
                .data(d3.range(1, me.xunits + 2, 1));
            verticals.enter()
                .append('line')
                .attr('x1', function (d) {
                    return (d + me.ox) * me.step
                })
                .attr('x2', function (d) {
                    return (d + me.ox) * me.step
                })
                .attr('y1', me.oy * me.step)
                .attr('y2', (me.oy + me.yunits + 1) * me.step)
                .style('fill', 'transparent')
                .style('stroke', '#101010')
                .style('stroke-dasharray', '3 7')
                .style('stroke-width', '0.25pt');
            let horizontals = me.back.append('g')
                .attr('class', 'horizontals do_not_print')
                .selectAll("g")
                .data(d3.range(1, me.yunits + 2, 1));
            horizontals.enter()
                .append('line')
                .attr('x1', me.ox * me.step)
                .attr('x2', (me.ox + me.xunits + 1) * me.step)
                .attr('y1', function (d) {
                    return (d + me.oy) * me.step
                })
                .attr('y2', function (d) {
                    return (d + me.oy) * me.step
                })
                .style('fill', 'transparent')
                .style('stroke', '#101010')
                .style('stroke-dasharray', '3 5')
                .style('stroke-width', '0.25pt');

        }
    }

    register() {
        let me = this;
        me.co.axiomaticPerformers.push(me);
    }


    perform() {
        let me = this;
        console.log(me.name + " Perform");
    }

    handle() {
        let me = this;
        console.log(me.name + " Handle");
    }

    handleSpells() {
        let me = this;
        console.log(me.name + " Handle spells");
    }

    handleArtefacts() {
        let me = this;
        console.log(me.name + " Handle artefacts");
    }

    goBack(){
        let me = this
        console.log("Going back!!")
    }

    postFetch(){
        let me = this
    }

    postEdit(){
        let me = this
    }

    edit(model,id){
        let me = this
        let data = null
        console.log(`[${me.name}] is ready to edit [${model}::${id}] !`)
        return data
    }

    randomize(model,id){
        let me = this
        let data = null
        console.log(`[${me.name}] is ready to randomize [${model}::${id}] !`)
        return data
    }

    fetch(model, id) {
        let me = this
        console.log(`Fetching [${model}] : ${id}`)
        $.ajax({
            url: 'ajax/fetch',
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
                me.datum['model'] = answer['model']
                me.datum['payload'] = answer['payload']
                me.postFetch()
                me.co.registerActions()
            },
            error: function (answer) {
                console.error('Error... ' + answer)
                me.co.registerActions()
            },
        })
    }

    signed(x){
        let result = x<0? ("-"+x): "+"+x
        return result
    }


    appendText(title,base_txt="",ox,oy,width,source,fontsize=1, opacity=1.0){
        let me = this
        let lines_written = 0
        if (!source){
            source = me.daddy
            console.log("daddy")
            console.log("source:",source)
        }
        if (!source){
            return 0
        }
        let aline = source.append('line')
            .attr('x1',ox)
            .attr('y1',oy-0.05*me.step)
            .attr('x2',ox+width)
            .attr('y2',oy-0.05*me.step)
            .style("stroke", "#E0E0E0")
            .style("stroke-width", '3pt')
            .style("stroke-linecap", 'round')
        let text = source.append('text')
            .attr('x',ox)
            .attr('y',oy)
            .attr('dx', 0)
            .attr('dy', 0)
            .style("text-anchor", 'start')
            .style("font-family", me.altFont)
            .style("font-size", fontsize + "pt")
            .style("fill", "black")
            .style("stroke", "#202020")
            .style("stroke-width", '0.5pt')
            .text(title)
        if (title.length>0) {
            lines_written += 1
            console.debug(`${lines_written} (title): ${title}`)
        }
        let txt = base_txt.split("§")
        while (txt.length>0){
            let line = txt.shift().trim()
            let tspan = text.append("tspan")
                .attr('x', ox)
                .attr("dy",fontsize+"pt")
                .style("stroke-width", '0.05pt')
                .text(line)
            let next_line = []
            // console.debug(line)
            lines_written += 1
            while (tspan.node().getComputedTextLength() > width) {
                let parts = line.split(" ")
                let word = parts.pop()
                line = parts.join(" ")
                if (line.length>0) {
                    tspan.text(line.trim())
                }
                next_line.splice(0,0,word)
            }
            console.debug(`${lines_written} : ${line}`)
            if (next_line.length>0){
                txt.splice(0,0,next_line.join(" "))
            }
        }
        console.debug(`Total lines: ${lines_written} x ${fontsize}`)
        return lines_written
    }

}
