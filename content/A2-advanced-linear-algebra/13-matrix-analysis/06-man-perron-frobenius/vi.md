---
title: Trong này không có dấu trừ
form: 2
quote: "Người ta hứa lúc ra về sẽ trả tôi lại."
by: "Một dấu trừ, vé gửi đồ số 14"
---

Cạnh cửa có một cái giá cắm ô, và trong giá cắm đầy dấu trừ. Có cái ngắn, có cái dài, có cái cán còn bịt bạc. Tấm bìa treo phía trên viết: *Xin gửi lại đây. Lúc về quý khách có thể nhận lại.*

Bà Dunmirra, đốc công của Xưởng Tối, chưa ai nhắc đã lộn hết túi ra. Bà vốn nghe máy bằng cách nhắm mắt, và hôm nay bà muốn nghe xem tấm biển sau cánh cửa kia làm gì khi trong phòng không ai lấy bớt đi được thứ gì. Oliver chen lên đầu hàng và gửi luôn hai cái. Cô bé Alice thì chẳng có gì để gửi, chỉ có một câu hỏi: một tấm biển không có dấu trừ có hứa hẹn điều gì không? Giáo sư Abel già giữ cửa cho cô vào.

## Hai chỗ xuất phát, một hướng

Tấm biển là một ma trận. Nó nhận một cú đẩy, ở đây là một cặp số cho hai mặt số, và trả lời bằng một cú đẩy mới. Trong căn phòng này, câu trả lời lại đi vào tấm biển ở nhịp sau. Tấm biển hôm nay chỉ gồm những số dương, và hai mặt số không được chỉ dưới $0$:

$$A=\begin{pmatrix}1&2\\4&3\end{pmatrix}$$

Kết thúc ra sao là do lúc bắt đầu, Oliver nói, và cậu sẵn sàng chứng minh. Cậu dồn hết vào mặt số thứ nhất, bắt đầu từ $(1;0)$. Alice phải dồn hết vào mặt số thứ hai, bắt đầu từ $(0;1)$. Không thể có hai chỗ xuất phát nào xa nhau hơn thế.

| Nhịp | Cú đẩy của Oliver | Tỉ lệ mặt số thứ nhất | Cú đẩy của Alice | Tỉ lệ mặt số thứ nhất |
|---:|---|---:|---|---:|
| 0 | $(1;\ 0)$ | 1 | $(0;\ 1)$ | 0 |
| 1 | $(1;\ 4)$ | 0,2 | $(2;\ 3)$ | 0,4 |
| 2 | $(9;\ 16)$ | 0,36 | $(8;\ 17)$ | 0,32 |
| 3 | $(41;\ 84)$ | 0,328 | $(42;\ 83)$ | 0,336 |
| 4 | $(209;\ 416)$ | 0,334 | $(208;\ 417)$ | 0,333 |

Tỉ lệ ở đây là số thứ nhất chia cho tổng hai số, chẳng hạn $9/25=0{,}36$. Nó không cho biết cú đẩy mạnh đến đâu, chỉ cho biết cú đẩy đi theo hướng nào. Sau bốn nhịp, nếu không dán nhãn thì chẳng ai phân biệt nổi hai cú đẩy, và cả hai tỉ lệ đều gần một phần ba.

![Hình 1. Tỉ lệ của mặt số thứ nhất, với cả hai chỗ xuất phát. Hai đường dao động quanh một phần ba, mỗi nhịp một gần hơn.](figs/01-vi.svg)

Cú đẩy có tỉ lệ một phần ba là $(1;2)$. Tấm biển biến nó thành $(5;10)$, tức là $5$ lần chính nó. Vậy $(1;2)$ là một vector riêng, một cú đẩy giữ nguyên hướng, và trị riêng của nó là $5$. Cả hai số trong đó đều dương. Một hướng như thế, cùng với con số ứng với nó, chính là điều mà tấm biển không có dấu trừ hứa hẹn. Đó là nội dung của **định lý Perron**: tấm biển gồm toàn số dương giữ nguyên đúng một hướng gồm toàn số dương. Cứ xuất phát không có dấu trừ thì từ đâu cuối cùng cũng về hướng ấy, trừ cú đẩy $(0;0)$.

Với tấm biển này, ta nhìn được vào bên trong, vì vector riêng còn lại là $(1;-1)$, trị riêng $-1$. Chỗ xuất phát của Oliver là $\frac13(1;2)+\frac23(1;-1)$. Phần thứ nhất mỗi nhịp lớn gấp $5$, phần thứ hai chỉ đổi dấu. Sau bốn nhịp, cú đẩy là $\frac{625}3(1;2)+\frac23(1;-1)=(209;416)$. Nhưng với tấm biển một nghìn mặt số thì chẳng ai biết các vector riêng. Dựa vào đâu mà tin rằng có một vector riêng gồm toàn số dương?

![Hình 2. Mọi cú đẩy không có dấu trừ nằm trong góc giữa hai trục. Sau một nhịp, chúng nằm trong hình quạt rộng giữa (1; 4) và (2; 3). Sau hai nhịp, chúng nằm trong hình quạt hẹp.](figs/02-vi.svg)

## Hai con số khép dần lại

Alice thì đem chia. Lấy một cú đẩy gồm toàn số dương, cho tấm biển trả lời, rồi chia câu trả lời cho cú đẩy, mặt số nào chia riêng mặt số ấy. Cô theo các cú đẩy của Oliver, kể từ nhịp 1. Với $(1;4)$, câu trả lời là $(9;16)$. Mặt số thứ nhất lớn gấp $9$, mặt số thứ hai lớn gấp $4$.

| Cú đẩy | Câu trả lời | Thương nhỏ nhất | Thương lớn nhất |
|---|---|---:|---:|
| $(1;\ 4)$ | $(9;\ 16)$ | 4 | 9 |
| $(9;\ 16)$ | $(41;\ 84)$ | 4,56 | 5,25 |
| $(41;\ 84)$ | $(209;\ 416)$ | 4,95 | 5,10 |
| *chỗ xuất phát khác:* $(1;\ 1)$ | $(3;\ 7)$ | 3 | 7 |

Qua từng nhịp, hai thương khép dần quanh số $5$, và số $5$ luôn nằm giữa chúng. Điều đó có lý do. Nếu mặt số nào cũng lớn lên ít nhất $4$ lần thì câu trả lời ít nhất bằng $4$ lần cú đẩy, xét trên từng mặt số. Bây giờ cho cả hai đi qua tấm biển lần nữa. Tấm biển chỉ nhân với số dương rồi cộng lại, nên cú đẩy lớn hơn cho câu trả lời lớn hơn. Thế là sau hai nhịp có ít nhất $4$ nhân $4$, sau $k$ nhịp có ít nhất $4^k$. Vậy về lâu dài, mỗi nhịp không thể tăng kém $4$ lần. Cũng theo cách ấy, mỗi nhịp không thể tăng quá $9$ lần.

Chỉ cần một dấu trừ là hỏng hết, vì nó biến "lớn hơn" thành "nhỏ hơn". Cái giá cắm ô đặt ở cửa là vì thế.

![Hình 3. Thương nhỏ nhất và thương lớn nhất. Ba thanh trên là của các cú đẩy của Oliver sau nhịp 1, 2 và 3. Thanh dưới là của một chỗ xuất phát khác, (1; 1). Thanh nào cũng chứa số 5.](figs/03-vi.svg)

Đó là **hai cận của Collatz và Wielandt**. Ở mỗi nhịp, chúng cho biết ta còn có thể sai bao nhiêu. Hàng cuối của bảng là một chỗ xuất phát riêng. Với cú đẩy $(1;1)$, hai thương chính là tổng của các hàng, ở đây là $3$ và $7$. Vậy con số cần tìm nằm giữa tổng hàng nhỏ nhất và tổng hàng lớn nhất, chưa cần chạy nhịp nào cũng biết.

## Cú đẩy không thể tốt hơn

Bây giờ đến lý do vì sao có hướng toàn số dương ấy. Ta chấm điểm cho mỗi cú đẩy: điểm của nó là thương nhỏ nhất. (Mặt số nào đang ở $0$ thì bỏ qua, vì không chia được cho 0. Vậy $(1;0)$ với câu trả lời $(1;4)$ được $1$ điểm, còn $(0;1)$ với câu trả lời $(2;3)$ được $3$ điểm.) Cú đẩy nào được điểm cao nhất?

![Hình 4. Thương của hai mặt số, tính theo tỉ lệ của mặt số thứ nhất. Đường đậm là số nhỏ hơn trong hai thương, tức là điểm của cú đẩy. Đỉnh của nó ở tỉ lệ một phần ba, nơi cả hai thương bằng 5.](figs/04-vi.svg)

Lấy $(1;1)$, được $3$ điểm. Câu trả lời là $(3;7)$. Ba lần cú đẩy chỉ là $(3;3)$, nên có phần dôi $(0;4)$, dồn cả ở mặt số thứ hai. Cho phần dôi ấy qua tấm biển, nó thành $(8;12)$. Số nào trên tấm biển cũng dương, nên chỉ một nhịp là phần dôi lan ra cả hai mặt số. Điều đó có nghĩa là cú đẩy $(3;7)$ vượt mức $3$ lần ở cả hai mặt số. Hai thương của nó là $5{,}67$ và $4{,}71$, và điểm của nó cao hơn $3$.

Với tấm biển gồm toàn số dương, cỡ nào cũng vậy. Chừng nào còn phần dôi ở một mặt số, chỉ một nhịp là nó lan ra khắp các mặt số, và điểm lại tăng. Vậy cú đẩy có điểm cao nhất $s$ thì không còn phần dôi nào. Câu trả lời của nó đúng bằng $s$ lần chính nó, nên nó là một vector riêng. Các số của nó đều dương, vì tấm biển gồm toàn số dương biến mọi cú đẩy khác vector 0 thành một câu trả lời toàn số dương.

Còn các vector riêng khác thì sao? Gọi $\mathbf w$ là một cú đẩy có cả dấu cộng lẫn dấu trừ, và giả sử tấm biển nhân nó với $\lambda$. Ở hàng nào cũng có phần triệt tiêu nhau. Bây giờ bỏ hết dấu trừ của $\mathbf w$. Không gì triệt tiêu nữa, và ở mỗi mặt số câu trả lời có cỡ lớn hơn trước. Trước đó, cỡ ấy gấp đúng $\lvert\lambda\rvert$ lần số trên mặt số của cú đẩy. Vậy bây giờ thương nào cũng lớn hơn $\lvert\lambda\rvert$. Điểm là một trong các thương ấy, nên cũng lớn hơn $\lvert\lambda\rvert$. Nhưng không cú đẩy nào được quá $s$ điểm. Suy ra $\lvert\lambda\rvert<s$. Với số phức cũng thế, vì các mũi tên chỉ những hướng khác nhau cộng lại thì ngắn hơn tổng độ dài của chúng. Các phần khác của cú đẩy ban đầu vì vậy tụt lại dần, chỉ còn hướng toàn số dương.

## Khi trên tấm biển có số 0

Oliver đọc lại tấm bìa. Trên đó không thấy nhắc gì đến số $0$. Cậu thử ba tấm biển:

$$\begin{pmatrix}0&1\\1&0\end{pmatrix}\qquad\begin{pmatrix}1&1\\0&1\end{pmatrix}\qquad\begin{pmatrix}0&1\\1&1\end{pmatrix}$$

Tấm thứ nhất đổi chỗ hai mặt số. Cú đẩy $(1;0)$ của cậu thành $(0;1)$, rồi lại $(1;0)$, cứ thế cho đến giờ uống trà. Nó có vector riêng dương $(1;1)$ với trị riêng $1$, nhưng $(1;-1)$ ứng với $-1$, và cỡ của hai trị riêng bằng nhau. Vậy chẳng phần nào tụt lại cả.

Khi tấm biển có số $0$, ta cần một sơ đồ, sách gọi là đồ thị có hướng. Mỗi mặt số là một chấm, và vẽ một mũi tên từ mặt số $j$ đến mặt số $i$ nếu số $a_{ij}$ dương, tức là nếu mặt số $j$ góp vào mặt số $i$.

![Hình 5. Sơ đồ của ba tấm biển. Từ mỗi mặt số có mũi tên đi đến những mặt số mà nó góp vào.](figs/05-vi.svg)

| Tấm biển | Từ mặt số nào cũng đến được mọi mặt số? | Có một số nhịp mà mọi chặng đều đi vừa đúng? | Cú đẩy về sau ra sao |
|---|---|---|---|
| Đổi chỗ | có | không, chúng luân phiên nhau | đổi qua đổi lại mãi |
| Phố một chiều | không, từ 1 chẳng bao giờ đến 2 | không | tỉ lệ của mặt số thứ hai nhỏ dần về 0 |
| Có vòng | có | có, hai nhịp | về một hướng toàn số dương |

Nếu từ mặt số nào cũng đến được mọi mặt số, tấm biển được gọi là **ma trận bất khả quy**. Khi ấy vẫn có một hướng toàn số dương và không có hướng thứ hai như thế, vì sớm muộn phần dôi cũng ghé qua mọi mặt số, tuy có thể không cùng một lúc. (Phần ghi chú bên dưới cho biết lời chứng minh vượt qua chỗ này bằng cách nào.) Nhưng có thể có trị riêng khác cũng lớn ngang như thế. Nếu có một số nhịp mà mọi chặng, từ mặt số nào đến mặt số nào, đều đi vừa đúng, tức là có một lũy thừa của tấm biển gồm toàn số dương, tấm biển được gọi là **ma trận nguyên thủy**. Khi ấy mọi điều đúng như với tấm biển gồm toàn số dương. Cái vòng ở mặt số thứ hai làm nên khác biệt, vì ở đó một phần cú đẩy có thể đợi một nhịp.

![Hình 6. Tỉ lệ của mặt số thứ nhất với cả hai chỗ xuất phát, dưới từng tấm biển. Đường cam bắt đầu từ (1; 0), đường xanh từ (0; 1). Chỉ tấm cuối cùng đưa hai đường về cùng một tỉ lệ nằm giữa 0 và 1.](figs/06-vi.svg)

## Người ta dùng nó để đếm gì

Nhiều thứ người ta đem đếm không bao giờ âm, chẳng hạn con vật hay lượt khách. Tấm biển cuối cùng chính là một gia đình chuột chũi, cũng sống dưới Thung lũng Cỗ Máy. Mặt số thứ nhất đếm con non, mặt số thứ hai đếm con trưởng thành. Mỗi năm, một con trưởng thành đẻ một con non và vẫn sống tiếp, còn con non nào cũng lớn lên thành con trưởng thành. Các con số lần lượt là $(1;0)$, $(0;1)$, $(1;1)$, $(1;2)$, $(2;3)$, $(3;5)$. Về lâu dài, mỗi năm gia đình ấy đông gấp $1{,}618$ lần, và số này là nghiệm dương của $\lambda^2=\lambda+1$. Cứ một trăm con thì có chừng $38$ con non, dù lúc đầu gia đình ấy ra sao.

| Mặt số đếm gì | Tấm biển nói gì | Hướng toàn số dương cho biết gì |
|---|---|---|
| Con vật ở từng lứa tuổi | Lứa nào sinh con, lứa nào sống tiếp | Về lâu dài mỗi lứa tuổi chiếm bao nhiêu phần |
| Khách xem các trang web | Các liên kết dẫn đi đâu | Mỗi trang chiếm bao nhiêu phần khách, nhờ đó máy tìm kiếm xếp được thứ tự các trang |

## Con đường đã đi

![Hình 7. Từ cái giá cắm ô đến một hướng chung cho tất cả.](figs/07-vi.svg)

::: {.verse}
**Gửi dấu trừ**

| Dấu trừ gửi lại ngoài hiên,
|     Vào phòng chỉ gặp một miền số dương.
| Hai người xuất phát hai đường,
|     Qua dăm nhịp đẩy chung phương cả đôi.
|
| Số không mà lọt vào ngồi,
|     Mũi tên vẽ đủ, xong rồi hãy tin.
:::

Lúc ra về, ai cũng nhận lại dấu trừ của mình. Trong giá còn sót một cái, chẳng ai chịu nhận. Alice lật nó lên và thấy cái nhãn: nó là của $(1;-1)$. Từ đầu đến giờ nó vẫn ở đó. Tấm biển gồm toàn số dương chỉ giữ nguyên một hướng toàn số dương. Hướng nào khác mà nó giữ thì phải có dấu trừ, hoặc phải có số phức.

Oliver đếm lại trong bảng. Chỉ bốn nhịp là đủ để quên ai đã xuất phát từ đâu, ít ra là với mắt thường. Bốn nhịp là nhanh hay chậm? Phải đợi bao lâu thì tùy vào điều gì?

## Bí mật toán học

> **Perron.** Cho ma trận thực $A$ cỡ $n\times n$ có mọi phần tử đều dương, và gọi $s=\rho(A)$ là cỡ lớn nhất của một trị riêng. Khi đó $s>0$ là một trị riêng bội 1, có vector riêng $\mathbf x$ gồm toàn số dương. Mọi vector riêng không có số âm đều là bội của $\mathbf x$, và mọi trị riêng khác đều có $\lvert\lambda\rvert<s$.
>
> **Bất khả quy và nguyên thủy.** Cho các phần tử của $A$ đều ít nhất bằng $0$. Vẽ mũi tên từ $j$ đến $i$ nếu $a_{ij}>0$. $A$ là **ma trận bất khả quy** nếu theo các mũi tên, từ mọi $j$ đều đến được mọi $i$, và là **ma trận nguyên thủy** nếu có một lũy thừa $A^m$ với $m\ge1$ gồm toàn số dương. Với $A$ bất khả quy, định lý Perron vẫn đúng, trừ khẳng định cuối. Với $A$ nguyên thủy, định lý đúng trọn vẹn (**Perron và Frobenius**).
>
> **Collatz và Wielandt.** Với $A$ bất khả quy và mọi $\mathbf x$ gồm toàn số dương:
> $$\min_i\frac{(A\mathbf x)_i}{x_i}\le\rho(A)\le\max_i\frac{(A\mathbf x)_i}{x_i}$$

Cách đọc các ký hiệu: $(A\mathbf x)_i$ là mặt số $i$ của câu trả lời, $x_i$ là mặt số $i$ của cú đẩy, còn $\min_i$ nghĩa là số nhỏ nhất trong các thương ấy. Khi $n=1$, chỉ tính là có đường từ mặt số 1 về chính nó nếu phần tử duy nhất dương.

Còn nợ bạn ba điều. Ở đây ta tin mà chưa chứng minh rằng có một cú đẩy đạt điểm cao nhất. Lời chứng minh nằm trong bộ giáo trình Math 3.0, mục 13.6 của tập về đại số tuyến tính nâng cao. Vì sao không có hướng toàn số dương thứ hai $\mathbf y$? Theo hai cận ở trên, nó cũng phải ứng với $s$. Hãy lấy $\mathbf x$ bớt đi $\mathbf y$, bớt nhiều hết mức mà chưa sinh ra dấu trừ. Còn lại một cú đẩy có số $0$ ở một mặt số nào đó. Nó cũng ứng với $s$, nhưng tấm biển lại biến nó thành câu trả lời toàn số dương, và hai điều này không thể cùng đúng.

Còn vì sao $s$ chỉ có bội 1? Vì $s$ chỉ ứng với một hướng, nên nếu còn một bản sao thứ hai của $s$ thì nó phải nằm trong một khối Jordan có hai số $s$ trên đường chéo và một số $1$ bên cạnh. Lũy thừa của khối ấy có phần tử $k\,s^{k-1}$, nên sẽ có cú đẩy mà câu trả lời sau $k$ nhịp, đem chia cho $s^k$, cứ lớn mãi không dừng. Nhưng cú đẩy nào cũng có cỡ nhỏ hơn một bội $c\,\mathbf x$ nào đó, xét trên từng mặt số. Sau $k$ nhịp nó vẫn nhỏ hơn $c\,s^k\,\mathbf x$, nên không thể lớn như thế được.

Với tấm biển bất khả quy, ta cho phần dôi đi qua $(I+A)^{n-1}$ thay vì qua $A$. Nhờ có $I$, một phần của phần dôi được đợi lại ở từng mặt số, mà không đường nào cần quá $n-1$ bước, nên lần này nó có mặt ở mọi mặt số cùng một lúc.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định lý Perron | Hai chỗ xuất phát, một hướng | Biết chuyện lâu dài mà không cần biết lúc đầu |
| Thương nhỏ nhất và lớn nhất | Cái thanh khép dần quanh số 5 | Biết mình còn có thể sai bao nhiêu |
| Điểm cao nhất | Phần dôi lan ra mọi mặt số | Hiểu vì sao có vector riêng toàn số dương |
| Ma trận bất khả quy | Sơ đồ mà từ đâu cũng đến được mọi nơi | Xét tấm biển có số 0 |
| Ma trận nguyên thủy | Cái vòng nơi cú đẩy có thể đợi | Chắc rằng không gì dao động mãi |
| Đổi chỗ | Hai mặt số luân phiên nhau | Nhận ra tấm biển không bao giờ chịu yên |

## Thử nghĩ xem

1. Tấm biển có hai hàng $1$, $1$ và $2$, $2$. Tổng các hàng cho biết gì về trị riêng lớn nhất? Hãy tìm hướng toàn số dương.
2. Ba mặt số đứng thành vòng tròn. Mặt số 1 chỉ góp vào mặt số 2, mặt số 2 chỉ góp vào mặt số 3, mặt số 3 chỉ góp vào mặt số 1. Tấm biển có bất khả quy không? Có nguyên thủy không? Nếu mặt số 1 còn góp vào chính nó thì điều gì thay đổi?
3. Một tấm biển gồm toàn số dương có tổng các hàng là $6$, $6$ và $6$. Trị riêng lớn nhất là bao nhiêu, và vì sao không cần biết từng số trên tấm biển?

::: {.answers}
**Lời giải.** 1. Trị riêng ấy nằm giữa $2$ và $4$. Câu trả lời cho $(1;2)$ là $(3;6)$, vậy hướng cần tìm là $(1;2)$ và trị riêng là $3$. 2. Tấm biển bất khả quy, vì có thể đi hết vòng. Nó không nguyên thủy: một cú đẩy chỉ ở một mặt số thì sau bao nhiêu nhịp cũng vẫn chỉ ở một mặt số. Khi mặt số 1 có vòng, cú đẩy có thể đợi ở đó, và sau vài nhịp nó có mặt cùng lúc ở cả ba mặt số, nên tấm biển là nguyên thủy. 3. Là $6$. Với cú đẩy $(1;1;1)$, thương nào cũng bằng $6$, mà trị riêng nằm giữa thương nhỏ nhất và thương lớn nhất.
:::

## Ghi chú lịch sử

**Số lớn nhất là 1.** Oskar Perron, người mà định lý mang tên, còn nổi tiếng vì một nghịch lý. Giả sử số tự nhiên lớn nhất là $N$. Nếu $N$ lớn hơn $1$ thì $N^2$ lớn hơn $N$, mà điều đó không thể xảy ra. Vậy $N=1$. Câu đùa ấy cho thấy chuyện gì có thể xảy ra khi một chứng minh mặc nhiên coi rằng cái lớn nhất có tồn tại. Những kỳ nghỉ, ông thường lên núi. Ông đã leo đỉnh Totenkirchl cao 2200 mét hơn hai mươi lần, lần cuối khi đã 74 tuổi.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Oskar Perron", MacTutor History of Mathematics, Đại học St Andrews.*

**Từ rung động đến một chứng minh ngắn hơn.** Cuối sự nghiệp, Georg Frobenius nghiên cứu những ma trận không có số âm. Ông đưa ra khái niệm bất khả quy cho ma trận, trong các bài báo viết vào khoảng năm 1910. Năm 1942, Helmut Wielandt được điều về một viện khí động lực học ở Göttingen và phải giải các bài toán về rung động. Việc của ông là ước lượng trị riêng, và ông ngạc nhiên khi thấy tính ra con số cụ thể lại khó đến thế, và người tính thấy mình có trách nhiệm với từng con số đến thế. Một trong những đóng góp của ông là một chứng minh ngắn hơn cho định lý Perron và Frobenius.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Georg Frobenius" và "Helmut Wielandt", MacTutor History of Mathematics, Đại học St Andrews.*
