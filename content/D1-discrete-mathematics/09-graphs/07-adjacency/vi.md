---
title: Hai cách cất một tấm bản đồ
form: 2
quote: "Tôi từng là bản đồ của một nghìn hòn đảo. Người ta gấp tôi lại, và bây giờ tôi là cái lều."
by: "Một tờ giấy lớn trên bờ kè ở bến cảng"
---

Căn phòng dưới mái nhà sẽ nhường cho đàn bồ câu, còn phòng bản đồ thì dọn xuống cái buồng nhỏ dưới gầm cầu thang. Hội đồng thành phố đã quyết như thế, năm phiếu thuận, bốn phiếu chống. Bà giữ bản đồ xuống xem phòng mới, và bà chỉ xem được từ bên ngoài, vì hễ bà bước vào là chẳng còn chỗ nào để mà xem.

Hình vẽ thì tốn chỗ. Từ hôm con mèo nằm ngủ lên một tấm, bà cũng không còn tin hình vẽ nữa. Vì thế không hình nào được dọn đi, và thứ đem vào buồng phải là giấy có chữ, càng ít càng tốt. Nhưng người ta vẫn sẽ đến bên ô cửa nhỏ mà hỏi. Phải ghi một tấm bản đồ lại thế nào để vừa ít tốn chỗ, vừa trả lời được nhanh?

Oliver biết ngay một cách. Alice biết một cách khác. Bà giữ bản đồ cho hai bạn một giờ và năm hòn đảo ngoài khơi.

## Cái bảng và những tấm thẻ

Tấm bản đồ ấy thì cả ba đã thuộc lòng. Có năm chấm $a,b,c,d,e$, là Allisk, Borrisk, Cattisk, Dunnisk và Emmisk, và năm đường nối $ab,ac,bc,cd,de$. Các chấm nằm ở đâu không quan trọng, nên chẳng ai ghi điều đó lại.

Oliver kẻ một cái bảng. Mỗi hòn đảo được một hàng và một cột. Ở ô thuộc hàng $u$ và cột $v$, cậu viết $1$ nếu $u$ và $v$ được nối với nhau, viết $0$ nếu không. Đó là **ma trận kề** của đồ thị. Kề nhau nghĩa là được nối với nhau, còn ma trận là một bảng số. Ma trận này tên là $A$, và $A_{ac}=1$ có nghĩa là: ở hàng $a$, cột $c$ có số $1$.

Alice lấy năm tấm thẻ. Trên mỗi thẻ cô viết tên một hòn đảo, bên dưới ghi những đảo được nối với đảo ấy. Đó là các **danh sách kề** của đồ thị, mỗi chấm một danh sách.

![Hình 1. Một tấm bản đồ, hai cách cất. Bên trái là bảng của Oliver, bên phải là những tấm thẻ của Alice.](figs/01-vi.svg)

Không cần hình vẽ cũng kiểm tra được cả hai. Không đảo nào được nối với chính mình, nên trên **đường chéo chính**, tức là các ô đi từ góc trên bên trái xuống góc dưới bên phải, toàn là số $0$. Cây cầu $ac$ cũng là cây cầu $ca$, nên nếu lấy đường chéo ấy làm gương thì hai nửa bảng soi vào nhau vừa khít. Người ta gọi như thế là **đối xứng**. Cộng một hàng lại, ta được bậc của hòn đảo ở hàng đó, vì mỗi số $1$ là một láng giềng. Trên thẻ, bậc là số tên nằm dưới vạch kẻ.

Mỗi cây cầu có mặt hai lần trong bảng, và cũng có mặt trên hai tấm thẻ. Cho nên trong bảng có mười số $1$, trên thẻ có mười cái tên, gấp đôi số đường nối. Đó là bổ đề bắt tay ở truyện 9.3, lần này viết bằng mực.

## Hỏi qua ô cửa

Để biết cách nào hay hơn, họ mời giáo sư Abel, người vốn thích những câu hỏi chính xác. Ông đứng ngoài cửa mà hỏi, rồi đếm xem mỗi người phải đọc bao nhiêu ô hay bao nhiêu tên.

Ông hỏi giữa Borrisk và Dunnisk có cầu không. Oliver đặt ngón tay vào hàng $b$, cột $d$, đọc số $0$ là xong. Alice lấy thẻ của $b$ và phải đọc hết các tên trên đó, $a$ rồi $c$, mới dám nói là không.

Rồi ông hỏi tất cả láng giềng của Emmisk. Alice lấy thẻ của $e$ và đọc cái tên duy nhất trên đó. Oliver phải dò hàng $e$ qua cả năm ô, vì ô kế tiếp biết đâu lại là số $1$. Thế là mỗi người thắng một lần.

Cuối cùng họ ghi lại mỗi câu hỏi tốn bao nhiêu công, khi bản đồ có $n$ chấm và $m$ đường nối.

| Câu hỏi | Bảng | Thẻ |
|---|---|---|
| Phải viết bao nhiêu? | $n^2$ ô | $n$ thẻ với $2m$ tên |
| $u$ và $v$ có được nối không? | $1$ ô | nhiều nhất $\deg(u)$ tên |
| Láng giềng của $u$ là những ai? | $n$ ô | $\deg(u)$ tên |
| Đi qua hết các đường nối | $n^2$ ô | $2m$ tên trên $n$ thẻ |

::: {.verse}
**Bên ô cửa**

| Hỏi rằng: "Có chiếc cầu không?"
|     Bảng xem một chỗ là xong trả lời.
| Hỏi rằng: "Kể láng giềng coi!"
|     Bảng dò từng số, hết rồi mới thưa.
|
| Thẻ thì chẳng có số thừa,
|     Láng giềng có mấy, kể vừa bấy nhiêu.
| Hỏi cầu thì thẻ đọc nhiều:
|     Không cầu, phải đọc đủ điều mới hay.
:::

"Thế là hòa," Oliver nói. Với năm hòn đảo thì đúng là hòa.

## Một nghìn hòn đảo

Cả quần đảo có một nghìn hòn đảo và ba nghìn cây cầu. Oliver được làm trước. Cậu kẻ ô nhỏ hết mức mà tay còn viết nổi, mỗi ô rộng một xentimét, cao một xentimét, rồi bắt đầu dán các tờ giấy lại với nhau.

Một nghìn cột, mỗi cột một xentimét, là mười mét. Một nghìn hàng cũng là mười mét. Cái bảng có $1000\cdot1000=1\,000\,000$ ô. Đến trưa, bảng ra khỏi buồng. Hai giờ chiều, bảng qua khỏi thềm tòa thị chính. Bốn giờ, bảng nằm trên bến cảng, và ông trưởng cảng cho một chú bé đến hỏi đó là cái gì.

![Hình 2. Bảng của một nghìn hòn đảo trên bến cảng, rộng mười mét, dài mười mét. Mỗi ô vuông vẽ ở đây rộng một mét và chứa 10 000 ô của bảng.](figs/02-vi.svg)

Trong bảng có những gì? Mỗi cây trong $3000$ cây cầu cho hai số $1$, tất cả là $6000$ số $1$. Còn lại $994\,000$ ô đều là số $0$. Alice cũng viết đúng $6000$ cái tên ấy lên một nghìn tấm thẻ, trung bình mỗi thẻ sáu tên. Tất cả nằm gọn trong một hộp giày.

Phần lớn các bản đồ lớn đều như thế. Dù quần đảo có bao nhiêu đảo, mỗi đảo cũng chỉ có vài cây cầu. Khi số đường nối ít hơn số cặp rất nhiều, người ta gọi đồ thị là **thưa**, và khi ấy thì dùng thẻ. Máy tính cũng làm vậy với đường sá và với các nhóm bạn bè.

Nhưng cũng có những bản đồ mà Oliver đúng. Trong bản đồ các tuyến đò ở truyện 9.5, hễ hai đảo không có cầu thì được nối, có cầu thì không. Một nghìn hòn đảo có $1000\cdot999/2=499\,500$ cặp, nên có $499\,500-3000=496\,500$ tuyến đò. Viết lên thẻ thì thành $993\,000$ cái tên, gần bằng số ô của bảng, mà viết một cái tên lại tốn mực hơn viết một chữ số. Đồ thị mà gần như cặp nào cũng được nối thì gọi là đồ thị **dày**, và với loại này, bảng hay hơn. (Hoặc cứ cất những cây cầu, rồi trả lời ngược lại mỗi khi có người hỏi.)

![Hình 3. Hai cái bảng cho hai mươi hòn đảo. Ô sẫm là số 1. Bản đồ bên trái có ít cầu. Bản đồ bên phải có đường nối cho mỗi cặp mà bên trái còn thiếu.](figs/03-vi.svg)

Cho nên trước khi chọn, phải biết bản đồ ra sao, và phải biết người ta sẽ hỏi gì.

## Những số 0 giúp được việc gì

Sau cùng, giáo sư Abel hỏi một điều không ghi trong bảng mà cũng không ghi trên thẻ. Giữa $a$ và $d$ không có cầu. Đi từ $a$ đến $d$ bằng đúng hai cây cầu thì có mấy cách?

Hòn đảo ở giữa phải là láng giềng của cả hai. Oliver viết hàng $a$ trên, hàng $d$ dưới, rồi tìm những cột có số $1$ ở cả hai hàng. Nhân hai số trong mỗi cột với nhau thì đúng ở những cột ấy ta được $1$, còn mọi cột khác được $0$. Sau đó cộng lại.

| Cột | $a$ | $b$ | $c$ | $d$ | $e$ | Tổng |
|---|---:|---:|---:|---:|---:|---:|
| Hàng $a$ | 0 | 1 | 1 | 0 | 0 | |
| Hàng $d$ | 0 | 0 | 1 | 0 | 1 | |
| Tích | 0 | 0 | 1 | 0 | 0 | 1 |

Có một cách, đi qua Cattisk. Tổng $1$ được ghi vào hàng $a$, cột $d$ của một bảng mới. Oliver làm như thế với mọi cặp hàng, và cả với mỗi hàng ghép với chính nó. Trong tập về đại số tuyến tính, bảng mới là tích của ma trận với chính ma trận ấy, nên gọi là bình phương của $A$, viết là $A^2$.

![Hình 4. Bảng A và bình phương của A. Hai hàng a và d được tô màu trong A cho ra ô được tô màu ở hàng a, cột d của bình phương.](figs/04-vi.svg)

Trên đường chéo của $A^2$ là $2,2,3,2,1$, chính là các bậc. Phải như thế thôi: đi từ $a$ về $a$ bằng hai cây cầu nghĩa là đi ra rồi quay lại, và với cây cầu nào ở $a$ cũng làm được. (Ở đây một lối đi được phép dùng một cây cầu hai lần.)

Nhân với $A$ thêm một lần, ta được $A^3$, và bảng này đếm các lối đi qua ba cây cầu. Đây là một ô của nó, hàng $a$, cột $a$: đi ba cây cầu rồi về lại nhà. Hàng $a$ của $A^2$ cho biết có bao nhiêu lối đến từng đảo bằng hai cây cầu. Hàng $a$ của $A$ cho biết từ những đảo nào có cây cầu thứ ba dẫn về $a$.

| Cột | $a$ | $b$ | $c$ | $d$ | $e$ | Tổng |
|---|---:|---:|---:|---:|---:|---:|
| Hàng $a$ của $A^2$ | 2 | 1 | 1 | 1 | 0 | |
| Hàng $a$ của $A$ | 0 | 1 | 1 | 0 | 0 | |
| Tích | 0 | 1 | 1 | 0 | 0 | 2 |

Đó là hai lối $a,c,b,a$ và $a,b,c,a$. Không cầu nào dẫn từ một đảo về chính đảo ấy, nên ba cây cầu dẫn về nhà luôn đi qua ba hòn đảo khác nhau. Như thế là một tam giác, và có thể đi vòng theo hai chiều.

![Hình 5. Hai lối đi từ a qua ba cây cầu rồi về lại a. Cả hai đều vòng quanh cùng một tam giác.](figs/05-vi.svg)

Trên cả đường chéo của $A^3$ là $2,2,2,0,0$, tổng bằng $6$. Mỗi tam giác được đếm ở ba góc và theo hai chiều, tất cả sáu lần, nên bản đồ này có $6/6=1$ tam giác. Với tấm gỗ thứ nhất ở truyện 9.6, tức hình lăng trụ, tổng ấy là $12$, còn với hai tấm kia là $0$.

## Viết tên theo thứ tự khác

Trước khi đóng gói còn phải thử một điều. Oliver viết lại cái bảng ấy, nhưng lần này bắt đầu từ Emmisk rồi lùi dần về Allisk.

![Hình 6. Vẫn bản đồ ấy, với tên các đảo theo thứ tự khác. Những số 1 nằm ở chỗ khác.](figs/06-vi.svg)

Những số $1$ nằm ở chỗ khác hẳn. Hai cái bảng có thể khác nhau mà vẫn thuộc về cùng một bản đồ, y như hai hình vẽ. Đổi thứ tự các tên cũng giống như dời những chiếc ghim ở truyện 9.6. Thứ không đổi là các bất biến: mười số $1$, vẫn những bậc ấy, vẫn tổng bằng $6$. Vì vậy trên mỗi cái bảng cất trong buồng còn ghi thêm các đảo được xếp theo thứ tự nào.

## Con đường đã đi

![Hình 7. Cái bảng tốn bao nhiêu chỗ, và các lũy thừa của nó đếm những gì.](figs/07-vi.svg)

Đến tối, mọi thứ đã đâu vào đấy. Hộp thẻ đứng bên trái, bên phải là mấy cái bảng nhỏ cho những bản đồ có nhiều đường nối. Tờ giấy lớn của Oliver đã thành mái che cho lưới của dân chài. Phía trong cánh cửa, cậu ghim một bài thơ.

::: {.verse}
**Đi rồi về**

| Một cầu đi, một cầu về,
|     Bình phương đếm đủ mọi bề cho ta.
| Ba cầu trở lại hiên nhà,
|     Ắt là vừa dạo vòng qua ba bờ.
|
| Bảng không hề ngắm bản đồ,
|     Dò theo hàng số, từng ô cộng dồn.
| Một hình tam giác vẹn tròn
|     Đếm ra thành sáu, vẫn còn một thôi.
:::

Trong buồng vẫn còn thừa một chỗ, rộng bằng cái ghế dài. Bà giữ bản đồ đẩy một cái ghế dài vào đó, rồi bày lên những thứ mà bà không sao viết ra giấy được: mấy tấm gỗ cắm ghim, một bát nho, một hộp tăm và lọ đựng những đồng xu bạc. Bây giờ một tấm bản đồ đã có thể cất đi, đem so sánh và đem ra hỏi. Nhưng tất cả những việc ấy đều làm bằng bút chì. Đôi tay còn tìm ra được điều gì mà không cái bảng nào nói cho ta biết?

## Bí mật toán học

> **Ma trận kề:** với một đơn đồ thị có $n$ đỉnh, đó là bảng $A$ gồm $n$ hàng và $n$ cột, trong đó $A_{uv}=1$ nếu $u$ và $v$ được nối với nhau, và $A_{uv}=0$ nếu không. Bảng này đối xứng, $A_{uv}=A_{vu}$, và đường chéo chính bằng $0$. Tổng của hàng $v$ là $\deg(v)$.
>
> **Danh sách kề:** với mỗi đỉnh, một danh sách các láng giềng. Khi có $m$ cạnh, các danh sách có tất cả $2m$ mục.
>
> **Chọn cách nào:** ma trận trả lời câu "$u$ và $v$ có được nối không?" bằng một lần nhìn, và luôn cần $n^2$ ô. Danh sách cho ngay các láng giềng của một đỉnh, và chỉ cần $2m$ mục. Với đồ thị **thưa**, tức là số cạnh ít hơn số cặp rất nhiều, người ta dùng danh sách.
>
> **Lũy thừa:** $(A^2)_{uv}$ là số láng giềng chung của $u$ và $v$, còn $(A^2)_{vv}=\deg(v)$. $(A^3)_{uv}$ là số lối đi từ $u$ đến $v$ qua ba cạnh, trong đó một cạnh được phép dùng lại. Tổng đường chéo của $A^3$ bằng sáu lần số tam giác.

Ô $(A^2)_{uv}$ được tính như sau: nhân hàng $u$ với hàng $v$ của $A$, số với số tương ứng, rồi cộng lại. Trong tập về đại số tuyến tính, người ta lấy hàng $u$ và cột $v$. Ở đây hai cách cho cùng kết quả, vì $A$ đối xứng.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Ma trận kề | Hai đảo bất kỳ có một ô | Nhìn một lần là biết có cầu hay không |
| Danh sách kề | Hộp giày đựng thẻ | Bản đồ ít đường nối, đi từ chấm này sang chấm kia |
| Đối xứng, đường chéo bằng $0$ | Tấm gương trong bảng | Tìm ra chỗ viết nhầm |
| Thưa và dày | Mười mét toàn số 0 | Chọn cách ghi trước khi viết |
| $A^2$ | Hai hàng chồng lên nhau | Đếm láng giềng chung |
| $A^3$ | Ba cây cầu là về đến nhà | Đếm tam giác không cần hình vẽ |

## Thử nghĩ xem

1. Một cái bảng có số $1$ ở hàng $b$, cột $e$, và số $0$ ở hàng $e$, cột $b$. Bạn sẽ nói gì với người viết bảng?
2. Một đất nước có một triệu ngã đường và ba triệu con đường nối chúng. Bảng có bao nhiêu ô, và trên thẻ có bao nhiêu cái tên?
3. Với chiếc vòng bốn chấm $1,2,3,4$, số $(A^2)_{13}$ bằng bao nhiêu? Đường chéo của $A^3$ có tổng bằng mấy?

::: {.answers}
**Lời giải.** 1. Một trong hai ô đã bị viết sai. Cây cầu $be$ cũng là cây cầu $eb$, nên hai ô phải bằng nhau. Bảng không cho biết ô nào sai. 2. Bảng có $1\,000\,000\cdot1\,000\,000$ ô, tức số một với mười hai số 0 theo sau. Trên thẻ có sáu triệu cái tên. 3. Hai chấm $1$ và $3$ có láng giềng chung là $2$ và $4$, nên số ấy là $2$. Chiếc vòng bốn chấm không có tam giác, nên tổng bằng $0$.
:::

## Ghi chú lịch sử

**Con người trong một cái bảng.** Tháng 6 năm 1949, tạp chí Psychometrika đăng một bài của R. Duncan Luce và Albert D. Perry về các nhóm người. Chuyện ai qua lại với ai trước đó đã được vẽ bằng chấm và đường nối, trong những hình gọi là sociogram. Hai tác giả viết hình ấy thành bảng. Họ chỉ ra rằng các chuỗi người, và những nhóm gắn bó chặt chẽ mà họ gọi là clique, có liên hệ đơn giản với các lũy thừa của bảng. Họ viết rằng phương pháp này nhanh hơn và chắc chắn hơn những phương pháp kém hệ thống hơn. $A^3$ trong truyện này là một lũy thừa như thế.

*Nguồn: R. Duncan Luce và Albert D. Perry, "A method of matrix analysis of group structure", Psychometrika 14 (1949), trang 95 đến 116, bản tóm tắt trong cơ sở dữ liệu Crossref, đọc ngày 31 tháng 12 năm 2026.*
