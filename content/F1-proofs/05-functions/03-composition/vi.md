---
title: Áo trước, số sau
form: 2
quote: "Tôi làm đủ cả hai việc được giao. Còn thứ tự thì có phải việc của tôi đâu."
by: "Alice, với một ống tay áo ướt sũng"
---

"Xin cho biết số ạ!" Oliver nói với vị khách đầu tiên của ngày thứ Tư, khi chưa ai chạm vào chiếc áo của ông. Cậu từng thấy người giữ áo ở những nhà hát lớn đều nói câu ấy, nên cậu cũng muốn nói.

Vị khách nhìn chiếc áo của mình, nhìn Oliver, rồi hỏi đó là số gì. Ông hỏi thế là phải. Khách thì làm gì có số. Khách có áo, áo được treo lên móc, và móc mới có số. Ai muốn biết con số thì phải đi qua chiếc áo trước đã.

Ông Loxenn, người trông phòng gửi áo, chẳng nói gì. Ông đỡ lấy chiếc áo, treo lên, và ghi số "5" vào một mẩu giấy. Rồi ông nhìn ra cửa sổ. Trời bắt đầu mưa, và một giờ nữa sẽ có một trăm hai mươi người bước vào, mỗi người một chiếc áo **và** một chiếc ô.

Hai bước, xong bước này thì tới bước kia, nghe như chẳng thể nào sai được. Nhưng bước nào làm trước thì có khác gì không?

## Hai quy tắc làm thành một

Có ba vị khách đến sớm: một bác sĩ, một thợ bánh và một họa sĩ. Danh sách thứ nhất, gọi là $f$, cho biết áo nào của khách nào. Danh sách thứ hai, gọi là $g$, cho biết chiếc áo nào treo ở móc nào. Cô bé Alice đặt hai danh sách cạnh nhau.

![Hình 1. Trước hết là f, từ khách đến áo, sau đó là g, từ áo đến móc. Mũi tên dài bên dưới làm cả hai việc một lượt.](figs/01-vi.svg)

| Khách | Áo, theo quy tắc $f$ | Móc, theo quy tắc $g$ |
|---|---|---|
| bác sĩ | áo đen | 5 |
| thợ bánh | áo xanh | 2 |
| họa sĩ | áo kẻ sọc | 4 |

Lấy tay che cột giữa đi, ta vẫn còn một danh sách. Danh sách ấy đưa thẳng từ mỗi vị khách tới một con số, và chỉ một con số, vì $f$ cho đúng một chiếc áo, và $g$ cho chiếc áo ấy đúng một cái móc. Vậy là hai hàm nối tiếp nhau tạo thành một hàm mới, gọi là **hàm hợp** của hai hàm.

Muốn thế thì khúc giữa phải khớp. Áo nào $f$ đưa ra, $g$ cũng phải biết. Giả sử ông họa sĩ khoác lều đến nhà hát, danh sách thứ nhất sẽ ghi "lều", và danh sách thứ hai sẽ làm ngơ.

Ở đây còn có một điều nữa: chỉ một thứ tự là có nghĩa. "Tìm móc trước, tìm áo sau" thì chẳng ai làm theo nổi. Danh sách thứ hai chỉ biết áo, không biết khách, nên không thể hỏi nó trước, như Oliver vừa thấy.

## Quy tắc cho thanh treo dài

Để đón đám đông, phòng gửi áo có thanh treo dài với 240 cái móc cho 120 tấm vé. Các móc đi thành từng đôi. Móc 1 và 2 dành cho vé 1, móc 3 và 4 dành cho vé 2, và tiếp tục như thế. Trong mỗi đôi, áo treo ở móc trước, ô treo ở móc sau, để nước chảy xuống bên cạnh áo.

![Hình 2. Mấy đôi móc đầu tiên của thanh treo dài. Vé n có ô ở móc 2n, và áo ở móc ngay trước đó.](figs/02-vi.svg)

"Ô thì nhân đôi số vé," ông Loxenn dặn. "Áo thì nhân đôi, rồi bớt một." Vé 3 có ô ở móc 6, còn áo ở trước đó một móc, tức là móc 5. Oliver nhận treo ô, Alice nhận treo áo.

Alice có lý do để vội. Cô nghĩ mình có thể bớt một ngay từ đầu, khi con số còn nhỏ, rồi nhân đôi sau. Vẫn là hai bước ấy, mà đầu đỡ phải nhớ số to.

| Vé | Nhân đôi, rồi bớt một | Bớt một, rồi nhân đôi | Ô |
|---:|---:|---:|---:|
| 1 | $2-1=1$ | $0\cdot2=0$ | 2 |
| 2 | $4-1=3$ | $1\cdot2=2$ | 4 |
| 3 | $6-1=5$ | $2\cdot2=4$ | 6 |
| 4 | $8-1=7$ | $3\cdot2=6$ | 8 |

Chiếc áo của vé 3 tới móc 4. Ở đó đã có chiếc ô của vé 2, và ô cứ thế rỏ nước vào túi áo bên trái. Chiếc áo của vé 4 tới móc 6, gặp chiếc ô của vé 3. Cứ thế dọc theo thanh treo: từ vé 2 trở đi, áo nào cũng chung móc với chiếc ô ướt của vé liền trước. Còn với chiếc áo của vé 1, Alice cứ đi đi lại lại trước thanh treo, vì cô đang tìm móc số 0. Bên trái móc 1 là bức tường.

![Hình 3. Thứ tự sai. Áo của vé 2, 3 và 4 chung móc với chiếc ô của vé liền trước, còn áo của vé 1 thì không có móc.](figs/03-vi.svg)

::: {.verse}
**Bớt trước, nhân sau**

| Nhân đôi rồi mới bớt đi,
| cô đem bớt trước, có gì khác đâu?
| Áo anh vé bốn dầm lâu,
| vì ô vé trước trên đầu rỏ mưa.
|
| Áo cô vé một treo chưa?
| Bên kia móc một chỉ thừa vách ngăn.
:::

Oliver không cười, vì ống tay ướt không phải của cậu. Cậu viết hai cách làm ra cho vé $n$ và tìm chỗ chúng tách khỏi nhau. Nhân đôi trước thì được $2n$, rồi bớt một: $2n-1$. Bớt một trước thì được $n-1$, rồi tất cả được nhân đôi, kể cả phần đã bớt. Thế là thiếu mất hai: $2(n-1)=2n-2$. Vậy với vé nào Alice cũng treo lệch sang trái một móc, dù cô không tính sai một phép nào.

## Con mèo giảng lại cho rõ

Trong lúc hai bạn treo lại áo, chú mèo Euclid đi dạo. Trước cửa có một vũng nước, trên ghế có một chiếc áo choàng nhung. Chú nằm lên áo choàng, ngủ một lát, rồi đi qua vũng nước. Áo choàng vẫn khô. Lát sau chú làm ngược lại: đi qua vũng nước trước, rồi mới nằm lên áo choàng.

![Hình 4. Hai bước theo hai thứ tự. Áo choàng trước, vũng nước sau: áo khô. Vũng nước trước, áo choàng sau: áo ướt.](figs/04-vi.svg)

Cả hai lần chú đều làm đúng hai việc ấy, và nhìn chiếc áo là biết việc nào làm trước. Ai bảo thứ tự chẳng bao giờ quan trọng, cứ để con mèo trả lời: một phản ví dụ là đủ.

Cũng có những đôi quy tắc mà thứ tự không quan trọng. "Cộng 2" và "cộng 3" đổi chỗ cho nhau được, vì thứ tự nào thì cũng là cộng 5. Gặp một đôi khác, ta lại phải xem lại từ đầu.

Ở cửa hàng, thứ tự có thể đáng giá bằng tiền. Một món hàng giá 100 xu, khách được giảm 20 phần trăm và có thêm một phiếu trừ 10 xu.

| Thứ tự | Bước thứ nhất | Bước thứ hai |
|---|---|---|
| giảm giá trước, phiếu sau | $100-20=80$ | $80-10=70$ |
| phiếu trước, giảm giá sau | $100-10=90$ | $90-18=72$ |

Ở thứ tự sau, phần giảm giá chỉ là 20 phần trăm của 90, tức là 18. Hóa đơn nào cũng đúng, đúng với quy tắc của nó. Ai viết chương trình hay soạn hợp đồng thì phải ghi rõ bước nào làm trước.

Để viết "xong cái này thì tới cái kia", người ta dùng một vòng tròn nhỏ. Nếu $f$ làm trước và $g$ làm sau thì viết $g\circ f$, đọc là "g sau f", hay "g hợp f". Bước đầu tiên lại đứng bên phải, trông như có ai viết ngược. Nhưng hãy xem lại hai danh sách lúc đầu. Móc của bác sĩ là $g(f(\text{bác sĩ}))=g(\text{áo đen})=5$. Quy tắc $f$ đứng sát bác sĩ nhất, nên $f$ được hỏi trước rồi đưa câu trả lời cho $g$. Một dòng như thế được đọc từ trong ra ngoài.

Với thanh treo dài, gọi $d$ là quy tắc "nhân đôi" và $s$ là quy tắc "bớt một". Quy tắc của ông Loxenn là $s\circ d$, và với vé 3 thì $s(d(3))=s(6)=5$. Còn Alice đã dùng $d\circ s$.

## Ba bước, và một bước chẳng làm gì

Giáo sư Abel từ ngoài mưa bước vào, chìa ra tấm vé số 3 và trông thấy các danh sách. Từ ông tới tấm vé là một bước, "nhân đôi" là bước thứ hai, "bớt một" là bước thứ ba. Ông muốn biết hai bạn sẽ ghép hai bước đầu với nhau, hay ghép hai bước cuối.

Alice ghép hai bước đầu làm một: từ giáo sư tới thẳng số 6, rồi từ 6 đến 5. Oliver ghép hai bước cuối làm một: từ giáo sư tới 3, rồi từ 3 tới thẳng số 5. Cả hai đều đến móc 5, vì vẫn là một con đường, với ba bước ấy theo thứ tự ấy. Dấu ngoặc chỉ cho biết hai bước nào được ghép với nhau trước. Vì thế ta có thể bỏ dấu ngoặc và viết $s\circ d\circ p$, trong đó $p$ là bước đầu tiên.

Lại có một bước chẳng làm gì cả. Mùa hè, khi nhà hát đóng cửa, quy tắc của phòng gửi áo là "cái gì ở đâu cứ để yên đấy". Đó là **hàm đồng nhất**. Hàm này đối với các hàm cũng như phép cộng $0$ đối với các số. Ta cần đến nó khi muốn nói một vật đã trở về nguyên vẹn: khách gửi áo, rồi nhận lại đúng chiếc áo ấy, vậy hai bước ghép lại là hàm đồng nhất.

## Đường về

Những vị khách nào có áo ở móc 5, 6 hoặc 7? Hãy đi ngược lại, và gỡ bước cuối cùng ra trước. Trước khi bớt một, các số là 6, 7 hoặc 8. Trước khi nhân đôi, đó là 3 hoặc 4, còn 7 thì chẳng có gì, vì không số vé nào nhân đôi lên lại bằng 7.

![Hình 5. Đường về từ các móc 5, 6 và 7 tới vé 3 và vé 4. Bước cuối cùng được gỡ ra trước.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ hai danh sách đến một quy tắc, và việc mà thứ tự gây ra.](figs/06-vi.svg)

::: {.verse}
**Mèo, vũng nước và áo nhung**

| Mèo qua vũng nước trước tiên,
| rồi lên áo ngủ, nhung liền ướt ngay.
| Ngủ xong mới lội, lạ thay,
| áo nhung khô ráo, mèo này ướt chân.
|
| Từ bên phải đọc sang dần,
| ngoặc dời tùy ý, xoay vần thì sai.
:::

Mười giờ tối, chiếc áo nào cũng đã ở đúng móc của mình, và những chiếc bị ướt đã gần khô. Oliver đi dọc thanh treo, tìm xem có móc nào treo hai chiếc áo không, và không thấy. Hay tối nay chỉ là may thôi? Hay là ngay từ khi chưa có ai đến, ta đã có thể biết chắc rằng hai tấm vé không bao giờ gặp nhau ở một cái móc?

## Bí mật toán học

Dòng $f:A\to B$ nói rằng $f$ đưa mỗi phần tử của $A$ tới một phần tử của $B$. Tập hợp $f^{-1}(T)$ là tạo ảnh của $T$, gồm mọi phần tử được $f$ đưa vào $T$.

> **Hàm hợp.** Cho các hàm $f:A\to B$ và $g:B\to C$. Hàm hợp $g\circ f:A\to C$ là hàm có $(g\circ f)(a)=g(f(a))$ với mọi $a\in A$. Dùng $f$ trước, rồi dùng $g$.
>
> **Thứ tự.** Nói chung $g\circ f$ và $f\circ g$ là hai hàm khác nhau, và nhiều khi chỉ một trong hai hàm có nghĩa. Một phản ví dụ đủ cho thấy điều đó: với $d(n)=2n$ và $s(n)=n-1$ trên các số nguyên, $(s\circ d)(1)=1$ còn $(d\circ s)(1)=0$.
>
> **Dấu ngoặc.** Với $f:A\to B$, $g:B\to C$ và $h:C\to D$ ta có $h\circ(g\circ f)=(h\circ g)\circ f$. Chứng minh: tại mỗi $a\in A$, cả hai vế đều có giá trị $h(g(f(a)))$, mà hai hàm có cùng tập xác định, cùng tập đích và cùng các giá trị thì bằng nhau.
>
> **Hàm đồng nhất.** Hàm đồng nhất của $A$ là hàm $\mathrm{id}_A:A\to A$ với $\mathrm{id}_A(a)=a$. Với $f:A\to B$ ta có $f\circ\mathrm{id}_A=f=\mathrm{id}_B\circ f$.
>
> **Tạo ảnh đi ngược.** Với $T\subseteq C$ ta có $(g\circ f)^{-1}(T)=f^{-1}(g^{-1}(T))$.

Dòng cuối chính là đường về từ các móc 5, 6 và 7. Bước cuối cùng là $s$, nên hãy hỏi $s$ trước: $s^{-1}(\{5,6,7\})=\{6,7,8\}$. Sau đó hỏi $d$: $d^{-1}(\{6,7,8\})=\{3,4\}$. Đó là hai tấm vé phải tìm.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm hợp $g\circ f$ | Khách, áo, móc, và bàn tay che chiếc áo | Để ghép hai quy tắc thành một |
| Khúc giữa phải khớp | Ông họa sĩ khoác lều | Để biết hai quy tắc có ghép được không |
| Thứ tự | Con mèo ướt trên áo choàng nhung | Để luôn hỏi bước nào làm trước |
| Dấu ngoặc không quan trọng | Từ giáo sư tới số 5 theo hai cách | Để cắt một quy tắc dài ở chỗ nào tiện |
| Hàm đồng nhất | Phòng gửi áo giữa mùa hè | Để nói "chẳng có gì thay đổi" |

## Thử nghĩ xem

1. Quy tắc $t$ nhân với 3, quy tắc $u$ cộng thêm 2. Hãy tính $(u\circ t)(1)$ và $(t\circ u)(1)$. Có số nào mà hai thứ tự cho cùng một kết quả không?
2. Một hàm cho ứng với mỗi đứa trẻ người mẹ của em, một hàm khác cho ứng với mỗi người năm sinh. Ghép hai hàm theo thứ tự nào thì được, và kết quả cho biết điều gì?
3. Hãy tách quy tắc $x\mapsto\sqrt{x^2+1}$ thành ba bước và xếp chúng theo thứ tự. Nếu đi ngược lại thì gỡ bước nào ra trước?

::: {.answers}
**Lời giải.** 1. $(u\circ t)(1)=3+2=5$ và $(t\circ u)(1)=3\cdot3=9$. Không có số nào. Theo thứ tự đầu ta được $3x+2$, theo thứ tự sau ta được $3(x+2)=3x+6$, luôn lớn hơn 4 đơn vị. 2. Mẹ trước, năm sinh sau: kết quả là năm sinh của người mẹ. Thứ tự kia không có nghĩa, vì một năm thì không có mẹ. 3. Bình phương trước, rồi cộng 1, rồi lấy căn bậc hai. Khi đi ngược lại, căn bậc hai được gỡ ra trước, vì đó là bước cuối cùng.
:::

## Ghi chú lịch sử

**Chương trình nối nhau như vòi tưới vườn.** Ngày 11 tháng 10 năm 1964, Doug McIlroy ở Bell Laboratories viết một bản ghi nhớ về các chương trình máy tính. Ông viết rằng cần có cách nối các chương trình "như vòi tưới vườn", để vặn thêm một đoạn khi cần xử lý dữ liệu theo một cách khác. Về sau Dennis Ritchie giữ trang giấy ấy trên tường phòng làm việc, gắn bằng một miếng nam châm. Ý tưởng đó sống dậy trong hệ điều hành Unix dưới tên "đường ống": kết quả của chương trình này chảy thẳng vào chương trình kế tiếp. Một dòng lệnh có ba chương trình và hai đường ống chính là một hàm hợp, và ở đó các đoạn cũng phải khớp nhau, thứ tự cũng quan trọng.

*Nguồn: D. M. Ritchie, "Prophetic Petroglyphs", Bell Labs, kèm ảnh trang giấy năm 1964.*

**Mũi tên ra đời khoảng năm 1940.** Euler đã dùng ký hiệu $f(x)$ từ năm 1734. Mũi tên trong $f:A\to B$ trẻ hơn chừng hai trăm năm. Năm 1971, Saunders Mac Lane viết rằng mũi tên xuất hiện trong ngành tô pô vào khoảng năm 1940, có lẽ lần đầu trong các bài báo hoặc bài giảng của Witold Hurewicz. Chẳng bao lâu mũi tên thay cho một cách viết thỉnh thoảng gặp trước đó, $f(X)\subset Y$. Mac Lane nhận xét rằng ở đây một ký hiệu, tức mũi tên, đã dẫn tới một khái niệm là phạm trù, một lý thuyết trong đó phép hợp giữ vai chính. Nhờ mũi tên, ta nhìn là biết khúc giữa có khớp không: đầu mũi tên thứ nhất phải chạm chỗ mũi tên thứ hai bắt đầu.

*Nguồn: J. Miller, "Earliest Uses of Function Symbols", MacTutor History of Mathematics, trích S. Mac Lane, "Categories for the Working Mathematician", 1971.*
