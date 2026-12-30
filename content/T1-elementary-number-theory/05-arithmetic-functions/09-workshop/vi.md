---
title: Ca đêm
form: 2
quote: "Ban ngày người ta hỏi một con số đáng giá bao nhiêu. Ban đêm tôi chỉ xin nó nhấc chân lên cho tôi quét."
by: "Cây chổi của phòng hồ sơ ước số"
---

Ban đêm, phòng hồ sơ ước số thuộc về ông trực đêm. Ông đi hai đôi tất lồng vào nhau để không ồn hơn bà trưởng phòng, rồi cầm đèn đi từ quầy này sang quầy khác, đem những thứ người ta nghĩ ra ban ngày ra thử xem có chạy không. Thấy Alice và Oliver trèo qua cửa sổ, ông chẳng ngạc nhiên. "Coi chừng mấy đồng xu," ông nói.

Trên sàn sảnh có ba mươi đồng xu xếp thành ba hàng. Trên chiếc bàn bên cạnh là một bát mì ống với cúc áo, và một tờ giấy ghi biển số của mọi chiếc xe đỗ ngoài phố. Ai còn thức thì cứ việc thử.

## Phòng thí nghiệm

### 1. Ba mươi đồng xu

Mỗi đồng xu có một mặt trời ở mặt này và một mặt trăng ở mặt kia, và lúc đầu mặt trời đều ngửa lên. Bây giờ có ba mươi người lần lượt đi qua. Người số 1 lật mọi đồng xu. Người số 2 cứ hai đồng lại lật một đồng, tức là các đồng 2, 4, 6 và cứ thế. Người số 3 cứ ba đồng lật một đồng. Cứ như vậy cho đến người số 30, người này chỉ lật đồng 30.

::: {.play #night-coins}
![Hình 1. Ba mươi đồng xu sau khi người số 1 và người số 2 đi qua. Mặt trăng ở các đồng chẵn đã trở lại thành mặt trời.](figs/01-vi.svg)

**Câu hỏi thứ nhất.** Khi cả ba mươi người đã đi qua, những đồng xu nào ngửa mặt trăng? Hãy ghi lời đoán của bạn ra giấy, rồi mới cho họ đi.

**Câu hỏi thứ hai.** Làm lại từ đầu. Lần này bạn chọn ai được đi. Cuối cùng chỉ riêng đồng số 1 được ngửa mặt trăng. Bạn cho những ai đi?

Làm trên giấy: xếp ba mươi đồng xu thành các hàng mười đồng, cùng ngửa một mặt, và viết số bên dưới. Bạn đóng vai tất cả những người đi qua. Với câu hỏi thứ hai, hãy bắt đầu từ bên trái, và chỉ sang đồng tiếp theo khi đồng trước đã đúng.
:::

Đoán xong rồi hãy đọc tiếp. Một người lật một đồng xu khi số của người ấy là ước của số trên đồng xu. Vậy đồng số $n$ bị lật đúng bằng số ước của $n$, và đó là câu hỏi của quầy thứ nhất.

| Đồng xu | Những người lật đồng ấy | Số lần lật | Mặt ngửa lúc cuối |
|---:|:---|---:|:---|
| 6 | 1, 2, 3, 6 | 4 | mặt trời |
| 9 | 1, 3, 9 | 3 | mặt trăng |
| 12 | 1, 2, 3, 4, 6, 12 | 6 | mặt trời |
| 16 | 1, 2, 4, 8, 16 | 5 | mặt trăng |
| 30 | 1, 2, 3, 5, 6, 10, 15, 30 | 8 | mặt trời |

Còn lại năm mặt trăng, ở các đồng 1, 4, 9, 16 và 25. Lý do nằm ở băng giấy gập đôi. Các ước đi thành cặp, $d$ với $n/d$, và hai lần lật của một cặp thì khử nhau. Chỉ khi $n$ là số chính phương mới có một ước là số cùng cặp của chính mình, và lần lật ấy bị thừa ra.

Ở câu hỏi thứ hai, một khi đã bắt đầu thì bạn không còn được chọn nữa. Người số 1 phải đi, nếu không thì đồng số 1 vẫn là mặt trời. Lúc này đồng số 2 bị sai, mà những người sau không với tới được đồng ấy, nên người số 2 phải đi. Người số 3 cũng thế. Đồng số 4 đã bị người số 1 và người số 2 lật, đang ngửa mặt trời, vậy người số 4 phải ở nhà. Đồng số 6 đã bị người số 1, 2 và 3 lật, nên người số 6 phải đi. Cuối cùng, những người đã đi là:

$$1,2,3,5,6,7,10,11,13,14,15,17,19,21,22,23,26,29,30$$

Đó là những số không có hai khối giống nhau trong va li, đúng những số được đóng dấu cộng hoặc dấu trừ ở quầy thứ năm. Ở mỗi đồng xu sau đồng đầu tiên, các con dấu cộng lại bằng 0, nên có bao nhiêu người mang dấu cộng thì có bấy nhiêu người mang dấu trừ. Gộp lại là một số chẵn, và đồng xu trở về mặt trời.

### 2. Những chiếc vòng mì ống

Trò này chỉ cần đồ trong bếp: mì ống ngắn, cúc áo lỗ to và một cuộn chỉ. Mỗi lần lấy năm món, xâu lại rồi buộc thành vòng. Nếu không kể vòng bắt đầu từ đâu thì có bao nhiêu vòng năm món khác nhau? Còn sáu món thì sao?

Tính trước, xâu sau. Với năm món có $2^5=32$ chuỗi. Xoay 0 món thì chuỗi nào cũng giữ nguyên. Mỗi phép xoay trong bốn phép còn lại chỉ giữ nguyên hai chuỗi gồm toàn một loại. Vậy có $(32+4\cdot2):5=8$ vòng.

![Hình 2. Tám vòng năm món. Hình tròn là cúc áo, hình vuông là mì ống.](figs/02-vi.svg)

Với sáu món, phép tính cho 14. Nhưng ai xâu xong rồi bày ra bàn thì có khi chỉ thấy 13. Phép tính không sai. Hãy nhìn hai chiếc vòng ở hình dưới đây. Khi còn nằm trên bàn thì xoay kiểu gì vòng thứ nhất cũng không thành vòng thứ hai. Nhưng hãy nhấc vòng thứ nhất lên, lật úp lại, và đó chính là vòng thứ hai.

![Hình 3. Hai vòng sáu món. Nằm trên bàn thì khác nhau. Được phép lật thì là một.](figs/03-vi.svg)

Vậy trước khi đếm, phải nói rõ thế nào thì được coi là giống nhau. Với ba, bốn và năm món thì không sao, vì vòng nào lật lại rồi xoay đi cũng trông như cũ. Đến sáu món thì lần đầu tiên có chuyện khác.

### 3. Đường tròn trong bãi đỗ xe

Lấy biển số của hai chiếc xe, mỗi biển lấy hai chữ số cuối. Nếu là 00 thì tính là 100. Hai số ấy có lạ nhau không? Ghi có hoặc không, rồi sang hai chiếc xe tiếp theo, cho đến khi đủ năm mươi cặp. Bạn sẽ ghi bao nhiêu lần chữ có?

Ở vườn cây sau phòng hồ sơ, ta đã thấy trong mọi cặp số đến 100 có 60,87 phần trăm là các cặp số lạ nhau. Nếu các chữ số cuối cũng như bốc thăm mà ra thì ta chờ đợi khoảng 30 lần có. May rủi không theo đúng con số ấy đâu. Nhưng cứ một trăm người làm thử thì chừng 96 người được một số từ 24 đến 37.

| Số lần có, trong 50 | 24 | 27 | 30 | 34 | 37 |
|---|---:|---:|---:|---:|---:|
| $\sqrt{6\cdot50:\text{số lần có}}$ | 3,54 | 3,33 | 3,16 | 2,97 | 2,85 |

Dòng thứ hai dành cho những ai thích được bất ngờ. Về lâu về dài, tỉ lệ các cặp số lạ nhau là $6/\pi^2$. Biết tỉ lệ thì tính ngược lại được: lấy 6 chia cho tỉ lệ rồi khai căn, ta được xấp xỉ $\pi$. Thế là bạn vừa đo đường tròn bằng những chiếc xe đang đỗ. Muốn có $\pi$ thì đây là một cách khá tồi. Nhưng chẳng ai vẽ đường tròn nào, vậy mà nó vẫn ở đó.

## Câu đố

Những câu đầu thì dễ. Với ba câu cuối, bạn nên lấy ghế mà ngồi.

1. Số nhỏ nhất có đúng 12 ước là số nào?
2. Có người chỉ cho bạn biết $\tau(m)$, $\tau(n)$ và $\tau(mn)$. Từ đó có biết được $m$ và $n$ có lạ nhau không?
3. Buổi chiều, quầy thứ năm đóng dấu theo quy tắc $\lambda$: dấu cộng nếu trong va li có một số chẵn khối, kể cả các khối giống nhau, và dấu trừ nếu có một số lẻ khối. Hãy cộng các con dấu ấy theo mọi ước của 12, rồi của 36. Với một số $n$ bất kỳ thì được bao nhiêu?
4. Trong một quyển sổ các tổng $g$, trang chẵn nào cũng ghi 1, trang lẻ nào cũng ghi 0. Quyển sổ $f$ nào cho các tổng ấy, tức là $g=f*1$?
5. Lấy các phân số $\frac1{360},\frac2{360},\dots,\frac{360}{360}$ và chỉ giữ lại những phân số không rút gọn được. Có bao nhiêu phân số như thế, và tổng của chúng là bao nhiêu?
6. Từ 1 đến 100 có bao nhiêu số không có hai khối giống nhau trong va li? Hãy đếm bằng các vòng gỗ, mỗi vòng cho một trong các bình phương $2^2$, $3^2$, $5^2$ và $7^2$.
7. Trong 100 ngày đầu, các số chẵn đã đến phòng hồ sơ bao nhiêu lượt? Ngày $n$ thì các ước của $n$ đến.
8. Bốn người thư ký treo mũ lên giá, và buổi tối, trong bóng đêm, mỗi người vớ lấy một chiếc. Trong 24 cách, có bao nhiêu cách mà không ai lấy đúng mũ của mình?

::: {.answers}
**Lời giải.**

1. Số 60. Số ước là một tích, mỗi số nguyên tố góp một thừa số, và thừa số ấy bằng số khối giống nhau cộng thêm 1. $12=3\cdot2\cdot2$ cho $2^2\cdot3\cdot5=60$. Các cách khác là $12=4\cdot3$ cho $2^3\cdot3^2=72$, $12=6\cdot2$ cho $2^5\cdot3=96$, và 12 đứng một mình cho $2^{11}=2048$.
2. Có. Nếu lạ nhau thì $\tau(mn)=\tau(m)\tau(n)$. Nếu có chung một số nguyên tố, xuất hiện $a$ lần trong số này và $b$ lần trong số kia, thì với số nguyên tố ấy, tích $mn$ cho thừa số $a+b+1$, bé hơn $(a+1)(b+1)=ab+a+b+1$. Vậy $\tau(mn)$ bị hụt.
3. Với 12, các ước 1, 2, 3, 4, 6, 12 cho $1-1-1+1+1-1=0$. Với 36 thì được 1. Với một lũy thừa của số nguyên tố, tổng là $1-1+1-\dots$, bằng 1 nếu số nguyên tố ấy xuất hiện một số chẵn lần, và bằng 0 nếu không. Tổng này có tính nhân. Vậy với số chính phương thì được 1, với mọi số khác thì được 0. Lại là những đồng xu lúc nãy.
4. Trang 2 của $f$ ghi 1, mọi trang khác ghi 0. Khi ấy tổng theo các ước của $n$ bằng 1 đúng lúc 2 là một trong các ước.
5. Có $\varphi(360)=96$ phân số. Nếu $k$ lạ với 360 thì $360-k$ cũng thế, và hai phân số ấy cộng lại bằng 1. Có 48 cặp, vậy tổng là 48.
6. Các vòng gọi $25+11+4+2=42$ số. Nằm trong hai vòng là các bội của 36, tức 36 và 72, cùng với số 100. Tích của hai bình phương khác thì đã quá lớn. Vậy có $100-42+2+1=61$ số. Cô thư ký đã 39 lần không đóng dấu gì, và $100-39=61$.
7. Số chẵn $2k$ đến vào những ngày là bội của $2k$, và số lần ấy bằng số lần $k$ đến trong 50 ngày đầu. Vậy số lượt bằng số lượt của tất cả các số trong 50 ngày, $D(50)=207$. Trong 100 ngày thì cả thảy có 482 lượt.
8. Bớt những cách mà một người đã định lấy đúng mũ của mình: $4\cdot6=24$. Trả lại những cách cho hai người đã định: $6\cdot2=12$. Bớt những cách cho ba người: $4\cdot1$, rồi trả lại một cách cho cả bốn. Vậy là $24-24+12-4+1=9$.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Có thể hỏi một số những gì? | Có mấy ước, tổng các ước, các số lạ, số khối, con dấu | Số lớn hơn chưa chắc có đáp số lớn hơn |
| Có phải hỏi cả con số một lần không? | Không, hỏi từng lũy thừa của số nguyên tố rồi nhân lại | Chỉ được cắt thành hai số lạ nhau: $12=4\cdot3$, không phải $2\cdot6$ |
| Một số có thể bằng tổng của chính mình không? | Có: $2^{k-1}(2^k-1)$, nếu $2^k-1$ là số nguyên tố | Chưa ai biết có số lẻ nào như thế không |
| Các quyển sổ từ đâu ra? | Trộn hai quyển theo các cặp $d$ và $n/d$ | Chỉ gỡ được khi trang 1 khác 0 |
| Từ các tổng làm sao trở về? | Dùng các con dấu: $f=\mu*g$ | Phải hỏi đủ mọi ước của $n$ |
| Trung bình có bao nhiêu ước? | Khoảng $\log x$, tính đến $x$ | Không nói được gì về ngày mai |
| Về lâu về dài thì sao? | Có giới hạn, và có hàng rào cho sai số | Giới hạn không nhất thiết phải chạm tới |
| Làm sao đếm mà không đếm trùng? | Bớt đi, trả lại, rồi lại bớt đi | Đừng dừng giữa chừng |

::: {.verse}
**Ca đêm**

| Ban ngày khách đến đông vui,
|     Ban đêm chỉ một đèn lui tới thềm.
| Hỏi từng khối nhỏ trong đêm,
|     Hỏi xong nhân lại, êm đềm mà ra.
| Tổng kia muốn gỡ, đây mà:
|     Cộng, trừ, để trắng, ấy là xong thôi.
| Từng ngày lúc đứng lúc ngồi,
|     Muôn ngày gộp lại thì rồi cũng êm.
:::

## Cánh cửa tiếp theo

Gần sáng, ông trực đêm pha trà rồi chỉ cho hai người xem con dấu lớn đã in gì lên lá thư. Đó là bản vẽ một nền gạch, và ông biết rất rõ, vì chính tay ông đã lát. Trước cửa phòng hồ sơ có 13 viên gạch vuông, xếp thành hai hình vuông: hình nhỏ 4 viên, hình lớn 9 viên. Ông thấy như thế là đẹp, và mùa xuân vừa rồi ông định lát y như vậy ở cửa sau. Ở đó ông có 11 viên.

Ông đã thử suốt mười một đêm. Lấy một hình vuông 1 viên thì còn 10 viên, lấy hình 4 viên thì còn 7, lấy hình 9 viên thì còn 2, mà chẳng số nào trong đó xếp được thành hình vuông. Rồi ông hỏi mua những chồng gạch khác, chồng nào cũng có một số nguyên tố viên, vì loại ấy bán rẻ, bởi rất khó đóng thùng.

![Hình 4. Nền gạch trước cửa, và những số nguyên tố xếp được thành hai hình vuông.](figs/04-vi.svg)

Alice nhìn hai hàng số rất lâu. Số 2 xếp được, 5, 13, 17 và 29 cũng xếp được. Số 3 thì không, 7, 11, 19, 23 và 31 cũng không. Không phải do lớn hay bé. Mà trong va li số nào cũng chỉ có một khối, nên hai quả chuông, các con dấu và quầy đếm ước đều trả lời tất cả như nhau. Vậy phải nghĩ ra một câu hỏi mới. Nhưng là câu hỏi nào? Vì sao 13 viên gạch xếp được thành hai hình vuông, còn 11 viên thì không bao giờ?
