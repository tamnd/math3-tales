---
title: Hai phép đếm lấp đầy một thửa ruộng
form: 2
quote: "Tôi có trồng cây với bà ấy đâu. Tôi trồng cây. Còn bà ấy cũng ở đấy là việc của bà ấy."
by: "Ông Pirrakarr, nói qua vai"
---

Mười một năm nay thửa ruộng chung không ai cắt cỏ, vì người gác đồi này cứ chờ người gác đồi kia làm trước. Cỏ đã cao bằng Oliver. Giữa đám cỏ, ông Pirrakarr đang đứng với một cái mai, mà cũng chẳng phải để cắt cỏ. Alice vừa đưa ông xem tấm bảng đá của bà Quennadom, trên đó mỗi tiếng chuông là một chấm phấn, và hóa ra ông cũng có một tấm bảng.

Trên mặt đồng hồ 7 vạch của mình, ông đã đi với bước dài 11. Nửa số chuyến là ba chuyến, dài $11$, $22$ và $33$ phiến đá, đi được một vòng, ba vòng và bốn vòng. Cộng lại là $1+3+4=8$ tiếng chuông, một số chẵn, cho nên $11$ là số chính phương trên mặt đồng hồ của ông. Số tiếng chuông chẵn thì có số chính phương, lẻ thì không: đó là bổ đề hôm qua, đúng khi độ dài bước là số lẻ. Trên bảng của bà có bảy chấm, số lẻ, và $7$ không phải là số chính phương ở bên bà.

Một chấm phấn thì ống tay áo nào quệt qua cũng mất. Ông Pirrakarr muốn thứ gì bền hơn, và bàn rằng cứ mỗi chấm nên trồng một cái cây. Ông chưa nói hết câu, mọi người đã nghe thấy tiếng một cái mai thứ hai ở phía tây thửa ruộng, bên kia màn sương.

Hai người không nói chuyện với nhau mà cùng trồng cây trên một thửa ruộng, thì làm sao để khỏi giẫm chân nhau?

## Hai tấm bảng, một thửa ruộng

Trên bảng của bà, số thứ tự chuyến đi ghi ở cạnh dưới, từ $1$ đến $5$, còn tiếng chuông chấm dần lên cao. Chấm cao nhất ở mức $3$. Bảng của ông có ba chuyến, còn tiếng chuông lên tới mức $4$. Hai tấm bảng không cùng hình dạng. Nhưng từ tối hôm trước, lúc Oliver xoay ngang tấm bảng, hai bạn đã thấy phải làm gì: các chuyến đi của ông thì đếm từ dưới lên, dọc theo bờ ruộng, còn tiếng chuông chấm dần sang phải.

Thế là tất cả các chấm nằm gọn trong một thửa ruộng năm cột ba hàng. Phần bà cần chỗ cho $5$ chuyến, mỗi chuyến nhiều nhất $3$ tiếng chuông. Phần ông cần chỗ cho $3$ chuyến, mỗi chuyến nhiều nhất $5$ tiếng. Lúc nào cũng vừa như vậy. Một chuyến đi có số bước chưa tới nửa số vạch thì số tiếng chuông cũng chưa tới nửa số phiến đá trong một bước.

![Hình 1. Bảng của bà, và bảng của ông xoay ngang. Bảng nào cũng có chỗ cho năm cột và ba hàng.](figs/01-vi.svg)

Oliver thấy lo. Bảy cây với tám cây, do hai người nhất định không nhìn nhau trồng: thế nào hai cái mai cũng chạm nhau, chỗ thì hai cây chen một hố, chỗ thì bỏ trống.

## Sợi dây căng qua ruộng

Muốn biết chuyện gì xảy ra, ta thử một chỗ: cột thứ ba, hàng thứ hai. Ở đấy có cây của bà không? Chuyến thứ $3$ bên bà dài $3\cdot7=21$ phiến đá. Muốn nghe tiếng chuông thứ hai phải đi $2\cdot11=22$ phiến. Bà thiếu một phiến, nên không có tiếng chuông thứ hai, và cũng không có cây. Thế còn ông? Chuyến thứ $2$ bên ông dài $2\cdot11=22$ phiến đá. Tiếng chuông thứ ba cần $3\cdot7=21$ phiến. Ông đủ, còn thừa một phiến. Vậy cây ấy là của ông.

Hai bên đã so cùng hai con số! Ở cột $x$, hàng $y$, câu hỏi luôn là: $7x$ và $11y$, số nào lớn hơn? Nếu $7x$ lớn hơn thì đến cuối chuyến thứ $x$, chuông bên bà đã kêu được $y$ tiếng, và cây là của bà. Nếu $11y$ lớn hơn thì cây là của ông. Không cây nào bị cả hai người nhận, cũng không chỗ nào bị bỏ quên, trừ phi có chỗ hai số bằng nhau.

| Hàng, từ trên xuống | 1 | 2 | 3 | 4 | 5 |
|:---|:---:|:---:|:---:|:---:|:---:|
| $y=3$: so $33$ với | 7 ông | 14 ông | 21 ông | 28 ông | **35 bà** |
| $y=2$: so $22$ với | 7 ông | 14 ông | 21 ông | **28 bà** | **35 bà** |
| $y=1$: so $11$ với | 7 ông | **14 bà** | **21 bà** | **28 bà** | **35 bà** |

Ông Pirrakarr làm nghề bện dây, nên ông nhìn chuyện này theo cách của ông. Những điểm có $7x=11y$ nằm trên một đường thẳng. Đường ấy bắt đầu ở góc ruộng $(0,0)$ và hướng tới điểm $(11,7)$, tít ngoài thửa ruộng. Ông đóng một cái cọc rồi căng một sợi dây. Bên phải và phía dưới sợi dây là phần của bà, phía trên là phần của ông.

![Hình 2. Thửa ruộng với mười lăm cây. Các cây dưới sợi dây là của bà Quennadom, các cây trên sợi dây là của ông Pirrakarr. Sợi dây chạy tiếp về phía điểm (11, 7).](figs/02-vi.svg)

Oliver bảo ruộng chật thế này thì kiểu gì dây cũng vướng phải một cây. Đúng là có chỗ suýt vướng. Các cây trồng cách nhau hai mét, mà sợi dây đi ngang thân cây ở $(3,2)$ chỉ cách mười lăm xăngtimét. Nhưng dây không chạm cây nào, và không thể chạm. Cây nằm đúng trên dây phải có $7x=11y$. Khi ấy $7x$ chia hết cho $11$. Vì $11$ là số nguyên tố và $7$ không chia hết cho $11$, nên $x$ phải chia hết cho $11$. Mà ruộng chỉ có các cột từ $1$ đến $5$.

::: {.verse}
**Sợi dây đi qua ruộng**

| Sợi dây ra ruộng sớm mai,
|   luồn qua mười mấy cây ngoài, cây trong.
| Có cây nín thở, lưng cong,
|   dây đi sát sạt mà không chạm vào.
| Dưới dây, trồng lấy cây nào
|   là cây bà ấy, ai vào mà tranh.
| Trên dây, tám gốc non xanh
|   là ông trồng đấy, để dành phần ông.
:::

## Mười lăm

Đến chiều thì ruộng kín cây. Hai người trồng ở hai bên, đều quay lưng vào sợi dây, và không ai nói với ai câu nào. Chỉ có một lần ông Pirrakarr nhận xét với cái mai của mình rằng ai mà đào khuya thế. Dưới dây có bảy cây, trên dây có tám cây. Cả thảy vừa kín ruộng, năm cột mỗi cột ba cây:

$$7+8=5\cdot3=15.$$

Alice nhìn dòng này một lúc. Mười lăm là số lẻ. Như thế hai số đếm không thể cùng chẵn, cũng không thể cùng lẻ. Một số chẵn, bên ấy có số chính phương. Một số lẻ, bên ấy không có. Đó chính là mối bất hòa của hai ngọn đồi, mà không ai phải biết trên mặt đồng hồ nào có những số chính phương nào. Chỉ cần biết thửa ruộng to chừng nào.

Bây giờ có thể bỏ hai số $7$ và $11$ đi. Lấy hai số nguyên tố lẻ khác nhau $p$ và $q$ bất kỳ.

- **Tiếng chuông.** Trên mặt đồng hồ $p$ vạch, đi với bước dài $q$, số tiếng chuông chẵn hay lẻ cho biết $q$ có là số chính phương ở đó không. Trên mặt đồng hồ $q$ vạch, đi với bước dài $p$, chuông cho biết điều ấy về $p$.
- **Hàng cây.** Tiếng của quả chuông thứ nhất là các cây dưới sợi dây căng từ góc ruộng về phía $(p,q)$, tiếng của quả chuông thứ hai là các cây trên sợi dây. Không cây nào nằm đúng trên dây.
- **Thửa ruộng.** Cho nên hai số tiếng chuông cộng lại bằng số cây của cả ruộng, là $\frac{p-1}2\cdot\frac{q-1}2$.

Nếu số này chẵn, hai số đếm cùng chẵn hoặc cùng lẻ, và hai câu trả lời giống nhau. Nếu nó lẻ, hai câu trả lời trái nhau. Đó là luật tương hỗ bậc hai, trọn vẹn, cho mọi số nguyên tố lẻ cùng một lúc. Hai hôm trước nó còn là một quy luật nhìn thấy trong bảng. Hôm nay nó đã được chứng minh, bằng một cái mai.

![Hình 3. Từ tiếng chuông đến định luật, qua ba bước.](figs/03-vi.svg)

Giáo sư Abel ngả mũ chào thửa ruộng. Ông bảo những điểm như gốc cây và góc ruộng này, có cả hai tọa độ là số nguyên, gọi là **điểm nguyên**, và đếm điểm nguyên là một trong những cách lập luận lâu đời nhất.

## Lỗi tại ai

Mười một năm nay đồi nào cũng biết chắc bên nào gây chuyện trước. Bây giờ thì tra được.

| Cột: mặt đồng hồ | Hàng: mặt đồng hồ | Thửa ruộng | Dưới dây và trên dây | Hai câu trả lời |
|:---:|:---:|:---:|:---:|:---|
| 11 | 7 | $5\cdot3=15$ | 7 và 8 | không và có |
| 3 | 7 | $1\cdot3=3$ | 2 và 1 | có và không |
| 7 | 5 | $3\cdot2=6$ | 3 và 3 | không và không |
| 11 | 5 | $5\cdot2=10$ | 4 và 6 | có và có |
| 13 | 7 | $6\cdot3=18$ | 9 và 9 | không và không |

Một tích chỉ lẻ khi cả hai thừa số đều lẻ. Vì thế hai câu trả lời chỉ trái nhau khi cả hai cạnh của thửa ruộng đều lẻ, mà cạnh $\frac{p-1}2$ lẻ khi và chỉ khi $p$ chia cho bốn dư $3$. Số ba lạ lùng hôm nọ từ đây mà ra. Không phải lỗi của ông Pirrakarr, cũng chẳng phải lỗi của bà Quennadom. Lỗi tại hình dạng thửa ruộng.

![Hình 4. Thửa ruộng của năm cặp số. Chỉ khi số cột lẻ và số hàng cũng lẻ thì số cây mới lẻ.](figs/04-vi.svg)

Bảng này cũng cho thấy thửa ruộng không nói những gì. Với $5$ và $7$, nó bảo "giống nhau". Với $5$ và $11$, nó cũng bảo "giống nhau". Nhưng cặp đầu cùng nói không, còn cặp sau cùng nói có. Muốn biết là câu nào thì vẫn phải đếm ít nhất một trong hai phần cây.

## Một cây nằm trên dây

Ta đã dùng đến chuyện hai số là số nguyên tố ở chỗ nào? Một lần ở bổ đề về quả chuông, một lần ở sợi dây. Thử lấy thửa ruộng cho hai mặt đồng hồ $15$ và $9$ vạch, bảy cột bốn hàng, rồi căng dây từ góc ruộng về phía $(15,9)$. Ở $(5,3)$ có một cây, vì $9\cdot5=45=15\cdot3$, và sợi dây xuyên đúng giữa thân cây. Quả chuông bên này nhận cây ấy, quả chuông bên kia cũng nhận. Hai bên đếm được $14$ và $15$ tiếng, cộng lại là $29$, mà ruộng chỉ có $28$ cây.

![Hình 5. Thửa ruộng cho 15 và 9 vạch. Sợi dây trúng cây ở (5, 3), vì 15 và 9 có ước chung là 3.](figs/05-vi.svg)

Cả hai số đều chia hết cho $3$, nên sợi dây gặp một chỗ hàng cột giao nhau quá sớm. Với $11$ và $9$ thì không có chuyện đó, dù $9$ không phải là số nguyên tố, và số cây lại khớp: $5\cdot4=20$. Như vậy riêng với thửa ruộng, chỉ cần hai số nguyên tố cùng nhau là đủ. Còn trên mặt đồng hồ chín vạch, quả chuông có còn biết gì về số chính phương hay không thì lại là chuyện khác, ta sẽ gặp sau.

## Con đường đã đi

![Hình 6. Con đường đã đi.](figs/06-vi.svg)

::: {.verse}
**Lưng quay lại với lưng**

| Người trồng bảy, người tám,
|   chẳng ai ngoái lại nhìn.
| "Ai đào gì muộn thế?"
|   rồi hai bên lặng im.
|
| Năm nhân ba là lẻ,
|   nên một đống lẻ thôi,
| đống kia đành phải chẵn,
|   khỏi trách nhau nữa rồi.
:::

Sáng hôm sau có một quả mộc qua nằm bên phần ruộng của ông Pirrakarr. Ông nhìn quả ấy hồi lâu rồi bảo chắc là nó lăn sang. Thửa ruộng thì phẳng lì.

Ông vẫn chưa hẳn vừa lòng. Ông công nhận là đám cây chứng minh được định luật. Nhưng cây cối, ông nói, không giải thích vì sao hai mặt đồng hồ lại biết đến nhau. Cây cối chỉ cho thấy các con số khớp nhau. Ông muốn một lý do nghe được bằng tai. Liệu có cách chứng minh nào không ai phải đếm gì cả, mà các số chính phương trên một mặt đồng hồ cùng lên tiếng một lượt?

## Bí mật toán học

> **Điểm nguyên:** điểm $(x,y)$ có cả hai tọa độ là số nguyên.
>
> **Hai phép đếm lấp đầy một hình chữ nhật:** cho $p$ và $q$ là hai số nguyên dương lẻ, nguyên tố cùng nhau, $h=\frac{p-1}2$ và $k=\frac{q-1}2$. Khi đó
> $$\sum_{x=1}^{h}\Bigl\lfloor\frac{qx}p\Bigr\rfloor+\sum_{y=1}^{k}\Bigl\lfloor\frac{py}q\Bigr\rfloor=h\cdot k.$$
>
> **Chứng minh luật tương hỗ:** cho $p$ và $q$ là hai số nguyên tố lẻ khác nhau, gọi hai tổng trên là $T_1$ và $T_2$. Theo bổ đề Eisenstein, $\left(\frac qp\right)=(-1)^{T_1}$ và $\left(\frac pq\right)=(-1)^{T_2}$. Do đó
> $$\left(\frac pq\right)\left(\frac qp\right)=(-1)^{T_1+T_2}=(-1)^{\frac{p-1}2\cdot\frac{q-1}2}.$$

Ký hiệu $\left(\frac pq\right)$ không phải là phân số. Nó bằng $1$ nếu $p$ là số chính phương trên mặt đồng hồ $q$ vạch, bằng $-1$ nếu không phải. Dấu $\lfloor\ \rfloor$ bỏ hết phần lẻ, chỉ giữ lại phần nguyên, nên $\bigl\lfloor\frac{qx}p\bigr\rfloor$ là số cây ở cột $x$ nằm dưới sợi dây.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai tấm bảng, một tấm xoay ngang | Chuyến của bà ghi ở cạnh dưới, của ông ghi ở cạnh bên | Đưa hai phép đếm vào một thửa ruộng |
| $7x$ hay $11y$ | Ai còn thừa một phiến đá | Chia mỗi cây cho đúng một người |
| Sợi dây | Dây đi cách gốc cây mười lăm xăngtimét | Không cây nào bị nhận hai lần, vì $11$ nguyên tố |
| $T_1+T_2=hk$ | $7+8=15$ | Chứng minh định luật |
| Lẻ nhân lẻ | Lỗi tại hình dạng thửa ruộng | Giải thích trường hợp cả hai số dư $3$ |
| Cây nằm trên dây | Hai quả chuông kêu cho một thân cây | Cho thấy ước chung làm hỏng điều gì |

## Thử nghĩ xem

1. Vẽ thửa ruộng cho hai mặt đồng hồ $5$ và $3$ vạch. Có bao nhiêu cây, cây nào của ai, và chúng nói gì về $3$ và $5$?
2. Bà Quennadom biết thửa ruộng cho $13$ và $7$ có $18$ cây, trong đó $9$ cây là của bà. Bà biết được gì về câu trả lời ở đồi bên kia? Trong hai con số ấy, bà cần biết chính xác số nào?
3. Lấy hai mặt đồng hồ $15$ và $5$ vạch. Bây giờ có mấy cây nằm trên dây? Vì sao không cần vẽ cũng thấy được?

::: {.answers}
**Lời giải.** 1. Ruộng có hai cột một hàng, tức là hai cây. Một cây dưới dây vì $3\cdot2>5\cdot1$, một cây trên dây vì $3\cdot1<5\cdot1$. Hai số đếm đều là $1$, số lẻ, nên $3$ không phải là số chính phương trên mặt đồng hồ $5$ vạch, và $5$ cũng không phải trên mặt đồng hồ $3$ vạch. 2. $9$ cây còn lại là của ông, số lẻ, nên câu trả lời bên ông là không, giống bên bà. Bà không cần biết chính xác số nào cả. Chỉ cần biết $18$ là số chẵn và phần cây của bà là số lẻ. 3. Hai cây, ở $(3,1)$ và $(6,2)$. Sợi dây hướng tới $(15,5)$ cũng là sợi dây hướng tới $(3,1)$, vì cả hai số đều chia hết cho $5$. Cho nên cứ ba cột dây lại gặp một cây, mà ruộng có bảy cột.
:::

## Ghi chú lịch sử

**Ba trang và một hình vẽ.** Sợi dây và thửa ruộng là của Gotthold Eisenstein. Năm 1844 ông in một "chứng minh hình học" của định luật về thặng dư bậc hai trên một tạp chí toán ở Berlin, dài vẻn vẹn ba trang. Năm ấy ông tròn hai mươi mốt tuổi và mới vào đại học từ mùa thu năm trước. Trước ông, Gauss đã đếm theo cùng một cách, nhưng không vẽ hình. Eisenstein hay ốm đau và mất năm hai mươi chín tuổi. Ông kể về thời thơ ấu: "Hồi sáu tuổi, tôi hiểu chứng minh của một định lý toán học còn dễ hơn hiểu rằng thịt thì phải cắt bằng dao chứ không phải bằng nĩa." Con dao chia đôi thửa ruộng này là một đường thẳng.

*Nguồn: G. Eisenstein, "Geometrischer Beweis des Fundamentaltheorems für die quadratischen Reste", Journal für die reine und angewandte Mathematik 28, 1844; J. J. O'Connor và E. F. Robertson, "Ferdinand Gotthold Max Eisenstein", MacTutor.*
