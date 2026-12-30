---
title: Những cối xay gió trên sàn
form: 2
quote: "Cối xay gió để trong nhà thì chẳng ra được bột. Nhưng cũng chẳng ồn, nên tôi không nói gì với ông ấy."
by: "Vợ bác Rennagrun, người đã biết chuyện từ ba mươi năm nay"
---

Chính giữa sàn là một viên gạch, và trên viên gạch có một con mèo đang nằm.

Những tối không làng nào gọi, bác Rennagrun lại xếp cối xay gió. Bác giấu chuyện này với mọi người. Lệ làng đòi hình vuông, nên một thợ lát sàn lén chơi cối xay gió thấy mình có tội như kẻ săn trộm. Nhưng tối nay Alice và Oliver ra kho trả cái khay, thế là bắt gặp: một viên ở giữa, bốn cánh xung quanh, mỗi cánh dài ba viên. Trên viên giữa là Euclid, con mèo đã quyết định rằng chỗ ấy là của mình. Bác Rennagrun đỏ mặt. Bác xin lỗi hai bạn, rồi xin lỗi con mèo.

"Có mười ba viên thôi mà," bác nói. "Từ ngần ấy gạch xếp được ba cối khác nhau, bác xếp đủ cả rồi. Có một cối bác thích nhất, vì đẩy một cái là nó hết làm cối xay."

Bác nhấc con mèo ra, xếp chiếc cối thứ ba, rồi đẩy nhẹ từng cánh. Trước mắt cô bé Alice hiện ra một sàn chín viên và một sàn bốn viên. Cô nhớ lại những vị khách trên ghế. Liệu chính những chiếc cối xay này có thể cho biết vì sao số nguyên tố dư $1$ nào cũng là tổng của hai bình phương không?

## Chiếc cối thôi làm cối xay

Một chiếc cối xay gió được xếp như sau. Ở giữa là một sàn vuông cạnh $x$. Từ mỗi góc trong bốn góc của sàn giữa mọc ra một cánh. Cánh là một hình chữ nhật nằm dọc theo sàn giữa $y$ viên và vươn ra ngoài $z$ viên. Bốn cánh bằng nhau, cánh này xoay một phần tư vòng thì thành cánh kế tiếp. Cánh có thể dài hơn sàn giữa, khi đó nó thò ra quá góc.

![Hình 1. Chiếc cối có các số x = 3, y = 4, z = 2. Sàn giữa có 9 viên, mỗi cánh có 8 viên, cộng lại là 41 viên.](figs/01-vi.svg)

Vậy mỗi chiếc cối được cho bởi ba số nguyên $(x,y,z)$, số nào cũng ít nhất là $1$, và số viên gạch là

$$x^2+4yz$$

Một chiếc cối và ảnh của nó trong gương có cùng ba số ấy, nên ta tính là một chiếc.

Bây giờ hãy xem khi các cánh là hình vuông, tức là khi $y=z$. Ta có thể đẩy bốn cánh lại với nhau thành một sàn vuông cạnh $2y$. Chiếc cối biến thành hai sàn: $x^2+4y^2=x^2+(2y)^2$.

![Hình 2. Chiếc cối thứ ba của 13 viên có cánh vuông. Đẩy bốn cánh lại với nhau thì được sàn cho ban nhạc.](figs/02-vi.svg)

Đây là ba chiếc cối có $13$ viên:

| Cối $(x,y,z)$ | Sàn giữa | Bốn cánh | Cánh vuông? |
|---|---:|---:|---|
| $(1,1,3)$ | $1$ | $4\times3$ | không |
| $(1,3,1)$ | $1$ | $4\times3$ | không |
| $(3,1,1)$ | $9$ | $4\times1$ | có |

Câu hỏi nay có dạng mới. *Lấy một số nguyên tố chia cho $4$ dư $1$. Trong các cối của số ấy, có phải lúc nào cũng có một chiếc cánh vuông không?* Oliver đi lấy thêm gạch. Cậu nghĩ rằng gặp số nào cũng phải tìm từ đầu. Nhưng ta có thể biết chắc là có một thứ mà không cần đi tìm. Lý do của chuyện đó vừa bước qua cửa, mười đầu ngón tay lạnh cóng.

## Chín chiếc găng tay

Giáo sư Abel đặt găng tay lên bàn thợ. Ông móc từ túi này rồi túi kia ra, cả thảy chín chiếc. Ông thở dài bảo rằng mình lại đánh rơi một chiếc rồi. Ông có nhìn kỹ chiếc nào đâu. Vậy làm sao ông biết?

Găng tay đi theo đôi. Thứ gì đi theo đôi thì có số lượng chẵn, mà chín là số lẻ. Vậy ít nhất một chiếc không có bạn. Đó là chiếc nào, có mấy chiếc như thế, ông không nói được. Có thể là một chiếc lẻ bạn, có thể là ba, là năm. Nhưng số chiếc lẻ bạn phải là số lẻ.

![Hình 3. Bỏ các đôi ra là bỏ đi một số chẵn. Vì vậy số găng tay và số chiếc lẻ bạn cùng lẻ hoặc cùng chẵn.](figs/03-vi.svg)

Điều này dùng được theo cả hai chiều. Nếu số lượng tất cả là lẻ thì số vật lẻ bạn cũng lẻ. Còn nếu tình cờ biết rằng có đúng một vật lẻ bạn, ta biết ngay số lượng tất cả là lẻ, dù chưa hề đếm.

Vậy ta chỉ cần một quy tắc ghép mỗi chiếc cối xay với một bạn nhảy. Quy tắc phải công bằng: tôi nhảy với ai thì người ấy nhảy với tôi. Các nhà toán học gọi một quy tắc như thế là **phép đối hợp**. Cứ hình dung một điệu nhảy đôi, và chiếc cối nào phải nhảy với chính mình thì coi như đứng một mình. Những chiếc cối này biết hai điệu.

## Điệu thứ nhất: xoay cánh

Trong điệu thứ nhất, mỗi cánh xoay một phần tư vòng quanh góc của mình. Phần nằm dọc theo sàn giữa nay vươn ra ngoài. Vậy $y$ và $z$ đổi chỗ:

$$(x,\ y,\ z)\longleftrightarrow(x,\ z,\ y)$$

![Hình 4. Trong điệu thứ nhất, hai cối xay (3, 1, 2) và (3, 2, 1) nhảy với nhau. Cối cánh vuông xoay xong vẫn y nguyên, nên đứng một mình.](figs/04-vi.svg)

Ai đứng một mình ở điệu này? Chiếc cối xay nào xoay cánh rồi mà chẳng thay đổi gì, tức là có $y=z$. Đó đúng là những chiếc ta cần. Vậy nếu số cối có $p$ viên là số lẻ thì trong điệu thứ nhất phải có chiếc đứng một mình, và ta có hai sàn.

Mà số cối có lẻ không? Với $13$ thì có $3$ chiếc. Với số nguyên tố khác, ta sẽ phải đếm hết các cối, và việc đó cũng mệt chẳng kém gì đi tìm chiếc cánh vuông. Trừ khi có điệu thứ hai.

## Điệu thứ hai: giữ nguyên đường viền

Người tìm ra điệu này là Euclid. Con mèo đã quay về viên giữa của chiếc cối xay $(1,3,1)$, rồi vươn vai. Bác Rennagrun nói xin lỗi, xóa mấy vạch phấn, kẻ mấy vạch mới, và thế là con mèo có một sàn giữa ba nhân ba. Các cánh ngắn lại. Nhưng không viên gạch nào xê dịch, và đường viền vẫn như cũ.

![Hình 5. Một đường viền, hai chiếc cối xay. Ở hàng trên, sàn giữa nới từ 1 viên thành 9 viên. Ở hàng dưới, sàn giữa thu từ 9 viên còn 1 viên, và cánh của cối mới xoay theo chiều ngược lại.](figs/05-vi.svg)

Trong điệu thứ hai, bạn nhảy của một chiếc cối là chiếc cối kia có cùng đường viền, có khi phải soi qua gương. Nếu các cánh thò ra xa, ta có thể nới sàn giữa cho rộng hơn. Nếu sàn giữa rộng, ta có thể thu hẹp lại và trả gạch cho các cánh.

Hàng dưới của Hình 5 cho thấy tấm gương có mặt ở đâu. Cối $(3,2,1)$ có sàn giữa chín viên và bốn cánh mỏng. Giữ nguyên đường viền mà kẻ sàn giữa một viên thì mỗi cánh dày thành hai viên, nhưng các cánh lại xoay theo chiều ngược. Ta đã giao hẹn rằng ảnh trong gương vẫn là cùng một chiếc, nên bạn nhảy là $(1,2,2)$. Dưới đây là công thức, với ví dụ lấy từ các cối có $17$ viên:

| Nếu | thì cối mới là | Ví dụ |
|---|---|---|
| $x<y-z$ | $(x+2z,\ z,\ y-x-z)$ | $(1,4,1)\to(3,1,2)$ |
| $y-z<x<2y$ | $(2y-x,\ y,\ x-y+z)$ | $(3,2,1)\to(1,2,2)$ |
| $x>2y$ | $(x-2y,\ x-y+z,\ y)$ | $(3,1,2)\to(1,4,1)$ |

Dòng đầu và dòng cuối đảo ngược lẫn nhau, còn dòng giữa, dòng có tấm gương, tự đảo ngược chính mình. Còn thiếu hai trường hợp. Nếu $x=y-z$ thì số viên gạch là $(y-z)^2+4yz=(y+z)^2$, một số chính phương. Nếu $x=2y$ thì số ấy là bội của $4$. Số nguyên tố lẻ không rơi vào trường hợp nào như thế, nên với các cối của ta, công thức không bao giờ hỏng.

Ai đứng một mình ở điệu này? Dòng đầu và dòng cuối lúc nào cũng đổi sàn giữa, thêm $2z$ hoặc bớt $2y$. Ở dòng giữa, $x$ mới là $2y-x$, và nó chỉ bằng $x$ cũ khi $x=y$. Lúc đó $x-y+z=z$, nên không có gì thay đổi. Vậy chiếc cối có $x=y$ thì đứng một mình. Cánh của nó rộng đúng bằng sàn giữa, nên đó là một hình chữ thập. Số viên gạch là

$$x^2+4xz=x\,(x+4z)$$

Nhưng $p$ là số nguyên tố, và khi một số nguyên tố viết thành tích thì một thừa số phải bằng $1$. Thừa số $x+4z$ quá lớn, không thể bằng $1$. Vậy $x=1$ và $1+4z=p$. Có hình chữ thập này vì $p$ dư $1$, và chỉ có một hình vì $p$ là số nguyên tố.

## Chứng minh nằm trên sàn

Bây giờ cho hai điệu nhảy nối tiếp nhau.

Trong điệu thứ hai, đúng một chiếc cối xay đứng một mình, đó là hình chữ thập. Vậy số cối là số lẻ.

Sang điệu thứ nhất, số cối vẫn lẻ. Vậy ở đó phải có chiếc đứng một mình. Chiếc ấy có cánh vuông, và bốn cánh vuông ghép thành một sàn.

Chứng minh chỉ có thế. Không ai đếm các cối, cũng không ai tìm ra chiếc cánh vuông. Nhưng chắc chắn là có, chắc như chuyện giáo sư Abel thiếu một chiếc găng. Bác Rennagrun đi chầm chậm một vòng quanh chiếc cối trên sàn, ngắm từ mọi phía. Rồi bác ngả mũ chào.

Alice vẫn cứ đếm, vì cô muốn biết hai điệu nhảy ra sao khi xe gạch không phải là số nguyên tố dư $1$.

| Xe gạch | Số cối | Đứng một mình ở điệu thứ hai | Đứng một mình ở điệu thứ nhất |
|---:|---:|---:|---:|
| 13 | 3 | 1 | 1 |
| 17 | 5 | 1 | 1 |
| 41 | 11 | 1 | 1 |
| 21 | 4 | 2 | 0 |
| 33 | 10 | 2 | 0 |
| 11 | 0 | 0 | 0 |

Số $21=3\times7$ không phải số nguyên tố nên có hai hình chữ thập: một hình có $x=1$, và một hình có $x=3$, vì $3\times(3+4)=21$. Hai là số chẵn. Khi đó chuyện găng tay chẳng cho biết gì, và quả thật không có chiếc cối nào cánh vuông. Còn với $11$ thì không có lấy một chiếc cối, vì một sàn giữa và bốn cánh bằng nhau không bao giờ dư $3$.

## Phải có người dẫn nhảy

Oliver chưa hài lòng. Một chứng minh chỉ nói "có một chiếc" mà không nói chiếc nào thì cậu thấy giống tấm bản đồ kho báu chỉ ghi mỗi chữ *có*. Thứ bảy này phải lát sàn, cậu cần chính chiếc cối ấy.

Nhưng nhảy thì cậu biết. Cậu bắt đầu từ hình chữ thập, vì đó là chiếc cối xay ai cũng biết. Cậu nhảy điệu thứ nhất, rồi điệu thứ hai, rồi lại điệu thứ nhất, và ghi lại mình đang ở đâu.

![Hình 6. Chuyến đi qua các cối có 17 viên. Chuyến đi bắt đầu ở hình chữ thập và dừng ở chiếc cối cánh vuông. Ở bước cuối, đường viền giữ nguyên nhưng cánh của cối mới xoay theo chiều ngược lại.](figs/06-vi.svg)

Ở mỗi chiếc cối, điệu thứ nhất cho nhiều nhất một bạn nhảy, điệu thứ hai cũng vậy. Vì thế chuyến đi không bao giờ gặp ngã ba. Hãy hình dung mỗi chiếc cối là một căn phòng có hai cửa, mỗi điệu một cửa. Vào bằng cửa này, ra bằng cửa kia là hết cửa, nên không thể quay lại phòng cũ. Số cối là hữu hạn, nên chuyến đi phải dừng, ở một chiếc cối không có bạn nhảy. Trong điệu thứ hai, chỉ có hình chữ thập là như thế. Vậy chuyến đi dừng ở điệu thứ nhất, tại một chiếc cối cánh vuông. Với $17$, đó là $(1,2,2)$, và $17=1^2+4^2$. Chứng minh nay đã thành một phương pháp, bác Rennagrun dùng được với một mẩu phấn. Với số lớn thì phương pháp này chậm: có $1153$ viên, Oliver sẽ phải nhảy $158$ lần.

Còn với $21$ thì chuyến đi dẫn về đâu?

![Hình 7. Chuyến đi qua bốn chiếc cối có 21 viên bắt đầu ở một hình chữ thập và dừng ở hình chữ thập kia.](figs/07-vi.svg)

Hai hình chữ thập lẻ bạn là hai đầu của cùng một chuyến đi. Hình chữ thập thứ hai làm hỏng tất cả, vì chuyến đi dừng ở đấy.

## Con đường đã đi

![Hình 8. Một hình chữ thập đứng một mình ở điệu thứ hai buộc phải có một chiếc cối đứng một mình ở điệu thứ nhất.](figs/08-vi.svg)

Bác Rennagrun không giấu cối xay gió nữa. Gặp xe gạch là số nguyên tố dư $1$, bác xếp một hình chữ thập rồi bắt đầu nhảy. Giáo sư Abel, một bàn tay vẫn còn lạnh, lấy phấn viết lên bàn thợ:

::: {.verse}
**Chín chiếc găng tay**

| Găng tay từng cặp sóng đôi,
| Đếm ra số chẵn, chẳng rời một ai.
| Nếu mà đếm chín, thở dài:
| Có người lẻ bạn đứng ngoài bậc thềm.
|
| Cối xay khiêu vũ trong đêm,
| Một hình chữ thập lặng im một mình.
| Đổi sang điệu khác, thình lình:
| Tổng còn là lẻ, có hình lẻ đôi.
:::

Cửa kho lại mở, và một bác đánh xe đẩy vào một thùng gạch. Thùng này của hai làng muốn mở hội chung, và trên nắp có người đã viết *5 × 13*. Chẳng phải số nguyên tố chút nào. Số dư là $1$, nhưng sau chuyện của số $21$ thì không ai còn dám tin vào điều đó. Hai xe gạch tốt đem nhân với nhau thì ra xe thế nào?

## Bí mật toán học

> **Bổ đề (ghép đôi).** Cho $S$ là một tập hợp hữu hạn và $f:S\to S$ là một ánh xạ có $f(f(s))=s$ với mọi $s$, tức là một **phép đối hợp**. Khi đó số phần tử của $S$ và số **điểm bất động**, tức là số các $s$ có $f(s)=s$, cùng chẵn hoặc cùng lẻ.
>
> **Định lý (Fermat).** Mọi số nguyên tố $p\equiv1\pmod4$ đều là tổng của hai bình phương.
>
> **Chứng minh (Heath-Brown, Zagier).** Gọi $S$ là tập hợp các bộ ba số nguyên dương có $x^2+4yz=p$. Tập hợp này hữu hạn. Ánh xạ
> $$(x,y,z)\mapsto\begin{cases}(x+2z,\ z,\ y-x-z)&\text{nếu }x<y-z\\(2y-x,\ y,\ x-y+z)&\text{nếu }y-z<x<2y\\(x-2y,\ x-y+z,\ y)&\text{nếu }x>2y\end{cases}$$
> là một phép đối hợp trên $S$ có đúng một điểm bất động, đó là $\left(1,1,\tfrac{p-1}4\right)$. Vậy $S$ có một số lẻ phần tử. Khi đó phép đối hợp $(x,y,z)\mapsto(x,z,y)$ cũng có điểm bất động, và $p=x^2+(2y)^2$.

Cách đọc các ký hiệu: $f:S\to S$ là một quy tắc đưa mỗi phần tử của $S$ đến một phần tử của $S$. Mũi tên $\mapsto$ cho biết một phần tử đi đến đâu. Dấu ngoặc nhọn lớn liệt kê ba trường hợp, và mỗi lần chỉ đúng một trường hợp xảy ra. Điểm bất động chính là chiếc cối đứng một mình.

Bạn cần tự kiểm tra những gì? Thứ nhất, bộ ba mới gồm toàn số dương và có cùng số viên gạch. Ở trường hợp đầu, $(x+2z)^2+4z(y-x-z)=x^2+4yz$, vì phần còn lại triệt tiêu. Thứ hai, nhảy hai lần thì về chỗ cũ. Ở trường hợp đầu, sàn giữa mới $x+2z$ lớn hơn $2z$, tức là lớn hơn hai lần số thứ hai mới. Vì vậy lần sau ta rơi vào trường hợp thứ ba, và $2z$ lại bị lấy đi.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phép đối hợp | Một điệu nhảy đôi | Ghép đôi mà không sót thứ gì |
| Số vật lẻ bạn là chẵn hay lẻ | Chín chiếc găng tay | Biết có vật lẻ bạn mà không cần biết là vật nào |
| Cối xay gió $x^2+4yz$ | Một sàn giữa và bốn cánh | Nhìn một số nguyên tố theo nhiều cách cùng lúc |
| Điệu thứ nhất | Mỗi cánh xoay một phần tư vòng | Đứng một mình nghĩa là có hai sàn vuông |
| Điệu thứ hai | Con mèo vươn vai, đường viền giữ nguyên | Đứng một mình nghĩa là hình chữ thập, và số nguyên tố chỉ có một |
| Chuyến đi | Hết điệu này sang điệu kia | Biến chứng minh thành phương pháp |

## Thử nghĩ xem

1. Một cái hộp có số găng tay là số chẵn. Có chắc là không chiếc nào lẻ bạn không?
2. Chiếc cối $(1,1,1)$ có năm viên gạch. Hai điệu nhảy làm gì với chiếc cối này?
3. Số nguyên tố $p$ chia cho $4$ dư $1$. Giả sử $p$ chỉ là tổng của hai bình phương theo một cách. Có thể có hơn một chiếc cối $p$ viên với cánh vuông không?

::: {.answers}
**Lời giải.** 1. Không. Số chiếc lẻ bạn là số chẵn, nhưng có thể là $2$ hay $4$: hãy nghĩ đến hai chiếc găng không cùng đôi. Với $21$, số đó là $2$ ở điệu thứ hai. 2. Không làm gì cả. Đó là hình chữ thập nên đứng một mình ở điệu thứ hai, và có cánh vuông nên cũng đứng một mình ở điệu thứ nhất. Chuyến đi kết thúc trước khi bắt đầu, và $5=1^2+2^2$. 3. Không. Chiếc cối cánh vuông cho $p=x^2+(2y)^2$ với $x$ lẻ và $2y$ chẵn. Khi đã biết hai bình phương thì số lẻ là $x^2$, số chẵn là $(2y)^2$, nên chiếc cối cũng đã biết.
:::

## Ghi chú lịch sử

**Chứng minh trong một câu.** Tháng 2 năm 1990, tạp chí *American Mathematical Monthly* in một chứng minh của Don Zagier nhan đề dịch ra là "Chứng minh trong một câu rằng mọi số nguyên tố $p\equiv1\pmod4$ là tổng của hai bình phương". Hai điệu nhảy nằm trong câu ấy, dưới dạng công thức. Còn các bước kiểm tra thì ông viết là "thấy ngay được, và xin dành cho bạn đọc". Đó là bản rút gọn một chứng minh trước đó của Roger Heath-Brown, vốn bắt nguồn từ những ý tưởng của Joseph Liouville. Trong câu ấy chưa có cối xay gió nào. Đến năm 2007, Alexander Spivak mới tìm ra hình vẽ này cho một bài giảng mang tên "Những hình vuông có cánh".

*Nguồn: D. Zagier, American Mathematical Monthly 97 (1990), tr. 144; H. L. Chan, "Windmills of the minds", arXiv 2112.02556.*

**Chuyến đi và chiếc máy tính.** Chính Zagier nói rằng chứng minh của ông không chỉ ra cách tìm hai bình phương. Nhưng nếu dùng luân phiên hai phép đối hợp thì ta đến được đó. Hing Lun Chan đã viết lại định lý, những chiếc cối và cả chuyến đi bằng ngôn ngữ của một trợ lý chứng minh, tức là một chương trình không chấp nhận bước nào thiếu lý do. Công trình được công bố năm 2022. Bước nào "thấy ngay được", chương trình cũng đòi xem.

*Nguồn: H. L. Chan, "Windmills of the minds: an algorithm for Fermat's two squares theorem", CPP 2022, arXiv 2112.02556.*
