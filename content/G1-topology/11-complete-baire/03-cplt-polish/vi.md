---
title: Tấm vé dài vô tận
form: 2
quote: "Quý khách cứ lên bao nhiêu tầng tùy thích. Giờ đóng cửa có dán ở tầng trên cùng."
by: "Thông báo dưới chân cầu thang thư viện"
---

Từ sáng, bà thủ thư đã leo thang lên lấy một cuốn sách, và vì cầu thang không có bậc cuối, chẳng ai mong bà xuống trước giờ trà. Khách tới đành tự lo.

Thư viện là phần duy nhất của lâu đài đã làm xong. Ở đó mỗi cư dân có một ngăn kệ, mà cư dân là tất cả các số vô tỉ nằm giữa $0$ và $1$. Ông Baire, Alice và Oliver đến với một mong muốn giản dị: tìm một cư dân. Nhưng không ai viết nổi danh sách tất cả, còn biển tên có vô hạn chữ số thì chẳng cánh cửa nào đủ rộng.

## Hai điều một thư viện tốt phải có

Trên bàn có tờ nội quy, vỏn vẹn hai điều.

Điều một, thư viện phải có **mục lục**: một danh sách các chỗ trong xứ, sao cho gần mỗi chỗ, muốn gần bao nhiêu cũng được, đều có một chỗ ghi trong danh sách. Mục lục không cần ghi đủ mọi chỗ. Với đường thẳng thực, ta lấy các phân số, vì chúng xếp được thành danh sách. Với các số vô tỉ, ta phải lấy chính những số vô tỉ, chẳng hạn $\sqrt{\frac12}$ nhân với từng phân số khác $0$, vì tích ấy không bao giờ là phân số. Xứ có mục lục như thế gọi là **khả ly**.

Điều hai, ai đi theo bảng chỉ đường thì phải tới nơi. Nghĩa là phải có một cây thước đầy đủ, hợp với các tập mở của xứ. Truyện trước đã trao cho các số vô tỉ một cây thước như thế, đó là tờ hóa đơn của những người gác cửa.

Xứ nào giữ được cả hai điều thì gọi là **không gian Ba Lan**. Vì sao lại là Ba Lan thì cuối truyện sẽ kể.

| Xứ | Mục lục | Thước đầy đủ | Không gian Ba Lan? |
|---|---|---|---|
| mọi số thực | các phân số | thước thường ngày | phải |
| các số vô tỉ | $\sqrt{\frac12}$ nhân với từng phân số khác $0$ | tờ hóa đơn | phải |
| các phân số | tự chúng đã là một danh sách | chưa ai tìm ra | truyện sau sẽ rõ |
| mọi số thực, nhưng theo luật ở đó, hai số khác nhau luôn cách nhau $1$ ki-lô-mét | không có | chính thước này | không phải |

Hàng cuối cho thấy vì sao cần điều một. Ở xứ ấy chẳng ai có láng giềng gần, nên nhà nào cũng phải có tên trong mục lục, mà nhà thì nhiều quá.

## Cây vé

Cầu thang bắt đầu ngay sau bàn. Trên mỗi tầng có các cửa đánh số $1;2;3$ và cứ thế, không có cửa cuối. Sau mỗi cửa lại có thang lên tầng tiếp theo, và ở đó lại có các cửa $1;2;3$ và cứ thế. Khách xé cho mình một tấm vé từ cuộn giấy. Trên vé, mỗi tầng ứng với một số, và vé cũng không có số cuối: $3;1;4;1;5;\ldots$ nghĩa là vào cửa $3$, rồi cửa $1$, rồi cửa $4$, cứ thế đi mãi. Mỗi tấm vé như vậy là một điểm của xứ này. Ta gọi xứ ấy là cây vé, còn trong sách nó được ký hiệu là $\mathcal N$.

![Hình 1. Hai tấm vé trong cây. Chúng cùng vào cửa 3 và cửa 1, rồi rẽ hai ngả ở tầng thứ ba, nên cách nhau 1/4.](figs/01-vi.svg)

Khi nào hai tấm vé gần nhau? Khi hai người cầm vé đi chung được một quãng dài. Nếu họ vào cùng những cửa ở $n$ tầng đầu rồi rẽ hai ngả ở tầng kế tiếp thì khoảng cách là $\frac1{2^n}$.

| Vé này | Vé kia | Số tầng đi chung | Khoảng cách |
|---|---|---:|---:|
| 1; 1; 1; 1; ... | 2; 1; 1; 1; ... | 0 | 1 |
| 1; 1; 1; 1; ... | 900; 1; 1; 1; ... | 0 | 1 |
| 3; 1; 4; 1; ... | 3; 1; 5; 1; ... | 2 | 1/4 |
| chín số 2, rồi 1; ... | chín số 2, rồi 7; ... | 9 | 1/512 |

Hàng thứ hai phải nhìn một lúc mới quen mắt. Muốn tới cửa $900$ thì phải đi hết một hành lang dài, vậy mà ở xứ này, cửa $900$ cách cửa $1$ không xa hơn cửa $2$. Chỉ có tầng đầu tiên mà hai người rẽ hai ngả là đáng kể.

Tất cả các vé có cùng đoạn đầu làm thành một **phòng**, chẳng hạn phòng của mọi vé bắt đầu bằng $3;1$. Phòng nào cũng mở, vì ai cách một tấm vé trong phòng không quá $\frac14$ thì cũng có đúng đoạn đầu ấy. Phòng cũng đóng, vì ai ở ngoài thì có đoạn đầu khác, và những ai ở đủ gần người đó cũng vậy. Thế là phòng chẳng có biên, và ta không biết nên vẽ nét đứt hay nét liền.

::: {.verse}
**Bốn mươi tầng**

| Vé ghi cửa bốn trước tiên,
| Rồi sang cửa một, lại lên tầng nhì.
| Có người cùng bước tôi đi,
| Bốn mươi tầng gác chẳng khi nào rời.
| Tầng sau, người rẽ lối người,
| Tôi theo lối khác, hết đời chẳng sang.
| Cùng nhau càng lắm bậc thang
| Thì càng gần gũi, dẫu sang ngả nào.
| Còn ai khác cửa lúc vào
| Là xa hết mức, kêu gào chẳng nghe.
:::

Cây vé có giữ được nội quy thư viện không? Mục lục là danh sách những tấm vé mà kể từ một tầng nào đó chỉ toàn số $1$. Những vé như thế chỉ nhiều bằng các dãy số hữu hạn, và chúng xếp được thành một danh sách. Muốn tới gần một tấm vé nào, bạn chép bốn mươi số đầu của nó rồi viết tiếp toàn số $1$.

Và ai cũng tới nơi. Hãy lấy một dãy Cauchy gồm các tấm vé, chẳng hạn

$$2;1;1;1;\ldots\qquad 2;2;1;1;\ldots\qquad 2;2;2;1;\ldots$$

Kể từ một chặng nào đó, mọi vé cách nhau chưa tới $1$, nên chúng giống nhau ở tầng đầu. Kể từ một chặng muộn hơn, chúng giống nhau cả ở tầng hai. Ở mỗi tầng, ta ghi lại con số chung ấy. Ta được một tấm vé, ở đây là $2;2;2;2;\ldots$, và chuyến đi tới đúng tấm vé đó.

Vậy cây vé là một không gian Ba Lan. Nhưng nó không xếp được vào chiếc va li ở Chương 5, tức là nó không compact. Trong một xứ compact, từ mọi phủ mở đều chọn ra được hữu hạn tập là đủ phủ. Ở đây, các phòng sau cửa $1;2;3;\ldots$ ở tầng đầu tiên phủ kín cây, mà bỏ đi dù chỉ một phòng là có vé không được phủ. Phòng nhỏ nào cũng gặp đúng chuyện ấy ở tầng trên. Vậy không tấm vé nào có một vùng compact quanh mình, và cây vé cũng không compact địa phương. Một ngôi nhà chỉ có hai cửa ở mỗi tầng thì khác. Ngôi nhà ấy compact, và ta đã quen nó dưới tên tập Cantor, tức là phần còn lại khi bỏ một phần ba ở giữa của một đoạn, rồi của hai mảnh còn lại, và cứ thế. Đầy đủ và compact là hai tính chất khác nhau.

![Hình 2. Bên trái, mỗi tầng có hai cửa: cây này compact. Bên phải, hành lang nào cũng dài vô tận: cây này đầy đủ mà không compact.](figs/02-vi.svg)

## Số nào cầm vé nào?

Nếu cư dân không sống trong cây thì cây chỉ là một cầu thang đẹp mắt. Trên bàn có một cái máy tìm vé cho mỗi số $x$ nằm giữa $0$ và $1$. Máy lấy một băng giấy có hai cạnh $1$ và $x$, rồi cắt ra những hình vuông.

![Hình 3. Máy cắt những hình vuông lớn nhất có thể. Bên trái là băng giấy của 3/8: 2 hình, 1 hình, 2 hình, và không còn gì. Bên phải là băng giấy của √2 − 1: lần nào cũng 2 hình, và phần còn lại vẫn có hình dạng cũ. Số trong hình vuông là để đếm các hình cùng cỡ.](figs/03-vi.svg)

Trước hết máy cắt các hình vuông lớn nhất cắt được và ghi lại số hình. Còn thừa một băng nhỏ hơn. Máy lại cắt từ băng ấy những hình vuông lớn nhất, ghi số hình, và cứ thế. Nói bằng số thì thế này: lấy $\frac1x$, ghi phần nguyên, rồi làm tiếp với phần còn lại.

Người đầu tiên bỏ số của mình vào máy là ông Baire. Máy chỉ nhận số nằm giữa $0$ và $1$, mà nhà ông đáng lẽ ở $\sqrt2$. Ông bèn bỏ đi một ki-lô-mét chẵn và đưa vào $x=\sqrt2-1\approx0{,}4142$. Khi đó $\frac1x=\sqrt2+1=2+x$. Vậy có $2$ hình vuông, và phần còn lại đúng bằng $x$. Máy đọc $2$, rồi $2$, rồi $2$, và sẽ chẳng bao giờ đọc số nào khác. Mười một năm nay ông mang theo mình con số $1{,}41421\ldots$, mà trong các chữ số ấy chưa ai tìm ra quy luật nào. Giờ thì ông có một địa chỉ dài vô tận mà đọc một hơi là xong.

| Số | Chỗ | Vé |
|---|---:|---|
| $\sqrt2-1$ | 0,4142 | 2; 2; 2; 2; ... |
| $\sqrt{\frac12}$ | 0,7071 | 1; 2; 2; 2; ... |
| $\frac{\sqrt5-1}2$ | 0,6180 | 1; 1; 1; 1; ... |
| $\pi-3$ | 0,1416 | 7; 15; 1; 292; ... |
| $\frac38$ | 0,375 | 2; 1; 2 rồi hết |

Oliver chọn vé của $\frac38$ vì nó ngắn nhất, và chưa ai kịp đọc hết tấm vé thì cậu đã chạy lên thang. Cậu vào cửa $2$, cửa $1$, rồi cửa $2$. Sau đó không còn bậc thang nào nữa.

![Hình 4. Cầu thang của phân số 3/8 có ba tầng rồi hết.](figs/04-vi.svg)

Máy đã hết giấy để cắt. $\frac38$ cần một băng giấy $8$ nhân $3$, sau đó còn băng $3$ nhân $2$, băng $2$ nhân $1$, rồi hết. Các cạnh là số nguyên và mỗi lần một nhỏ đi, nên với phân số, việc cắt thế nào cũng phải dừng. Còn vé nào có số cuối thì ta tính lần lên được từ số ấy. Với $2;1;2$, ta được $\frac12$, rồi $1/(1+\frac12)=\frac23$, rồi $1/(2+\frac23)=\frac38$, và kết quả luôn là một phân số. Vậy các số vô tỉ chính là những số có vé dài vô tận. Oliver ngồi trên chiếc đệm dưới tầng thứ ba. Cậu vừa tìm ra điều này bằng thực nghiệm.

::: {.verse}
**Ba phần tám**

| Vé ghi: hai, một, hai.
| Oliver leo vội,
| Hết bậc thang lúc nào,
| Chân bước vào gió thổi.
|
| Biển treo: "Xin cẩn thận!
| Phân số leo chẳng lâu.
| Mẫu số cứ nhỏ dần
| Rồi hết, chẳng còn đâu."
:::

Hai số gần nhau có được hai vé gần nhau không? Mọi số giữa $\frac12$ và $1$ có vé bắt đầu bằng $1$, mọi số giữa $\frac13$ và $\frac12$ có vé bắt đầu bằng $2$, và cứ thế. Mỗi khoảng ấy lại được chia theo cùng một cách cho tầng hai, rồi lại chia nữa. Vậy mọi số có vé cùng một đoạn đầu, chẳng hạn $2;1$, là các số vô tỉ của cùng một khoảng, và hai đầu khoảng ấy là phân số. Khoảng này ứng với một phòng của cây.

Không cửa nào được quá nửa cái khoảng đang chia ở tầng của nó, nên khoảng ở tầng thứ $k$ dài không quá $\frac1{2^k}$. Vì thế, hai vé giống nhau trên một đoạn dài thì hai số gần nhau.

Ngược lại, một số vô tỉ không bao giờ đứng đúng ở đầu của khoảng nào, nên ai đủ gần nó thì cũng ở trong khoảng ấy, và vé có cùng đoạn đầu. Và mỗi vé dài vô tận là của đúng một số. Vậy các số vô tỉ giữa $0$ và $1$ có cùng hình dạng với cây vé: chúng đồng phôi.

![Hình 5. Các khoảng của tầng một, và bên dưới là khoảng của cửa 2 được phóng to, với những cửa riêng của nó.](figs/05-vi.svg)

Tới đây ta mới hiểu vì sao các phòng không có biên. Biên nằm ở các phân số, mà phân số thì không sống ở đây.

## Cuốn sách chỉ đường cho mọi xứ

Bà thủ thư có cuốn sách chỉ đường, xích hẳn vào chân bàn. Sách nói rằng vé này dùng được ở mọi không gian Ba Lan, dù trông lạ lùng đến mấy: ai thuộc cây vé thì tìm được mọi chỗ ở mọi xứ ấy. Trang đầu phủ kín cả xứ bằng một danh sách các vùng đóng, mỗi vùng rộng không quá $1$. Bạn chọn một vùng. Trang dành cho vùng ấy phủ nó bằng một danh sách các vùng đóng rộng không quá $\frac12$, trang sau nữa là $\frac14$, và cứ thế. Tấm vé cho biết ở mỗi trang phải chọn vùng số mấy.

![Hình 6. Hai trang của cuốn sách chỉ đường. Các vùng phủ kín xứ, và những vùng nhỏ hơn phủ kín vùng 2. Ở đây bốn vùng là đủ, nhưng danh sách có thể dài vô tận. Vé 2; 3; ... dẫn vào vùng tô đậm.](figs/06-vi.svg)

Ở đây cả hai điều nội quy đều được dùng tới. Trang nào cũng chỉ cần một danh sách vùng, vì ta lấy các vùng quanh những chỗ ghi trong mục lục. Còn các vùng của một tấm vé thì nằm lồng trong nhau và nhỏ dần, nên chuyến đi qua chúng là một dãy Cauchy, và nó tới nơi vì thước đầy đủ. Hai vé giống nhau trên một đoạn dài thì dẫn tới hai chỗ gần nhau. Và chỗ nào cũng có vé: ở mỗi trang, ta chọn một vùng có chứa chỗ ấy.

Có điều sách không hứa là mỗi chỗ chỉ có một vé, vì các vùng có thể chờm lên nhau. Ta đã gặp chuyện này ở số thập phân, vốn là một cuốn sách chỉ đường mà trang nào cũng có mười vùng: $0{,}5000\ldots$ và $0{,}4999\ldots$ dẫn tới cùng một nhà. Nói cho chính xác thì mọi không gian Ba Lan khác rỗng đều là ảnh của cây vé qua một ánh xạ liên tục.

## Con đường đã đi

![Hình 7. Từ hai điều nội quy tới cây vé, và từ cây vé tới mọi không gian Ba Lan.](figs/07-vi.svg)

Ông Baire chép tấm vé vào trang cuối cuốn sổ, vì những trang đầu để dành cho các lần tới nơi. Bốn rưỡi chiều, bà thủ thư xuống. Bà không tìm được cuốn sách, nhưng tìm được tấm bản đồ của cả lâu đài, và trông nó thật thảm hại. Có người đã giăng lên đó những sợi chỉ, mỗi phân số một sợi, hết sợi này tới sợi khác, và vẫn còn đang giăng. Sợi chỉ thì mảnh, nhưng nếu có cả một danh sách sợi chỉ dài vô tận thì rốt cuộc chúng có phủ kín được tấm bản đồ không? Hay lúc nào cũng còn một chỗ để trốn?

## Bí mật toán học

> **Không gian Ba Lan:** không gian tô pô có một tập trù mật đếm được (khả ly) và có ít nhất một metric đầy đủ sinh ra tô pô của nó (khả metric đầy đủ).
>
> **Cây vé $\mathcal N$:** các điểm là những dãy số tự nhiên $x=(x_0;x_1;x_2;\ldots)$. Nếu $x\ne y$ và $n$ là chỉ số đầu tiên mà $x_n\ne y_n$ thì $d(x,y)=2^{-n}$. Metric này đầy đủ, $\mathcal N$ là không gian Ba Lan, và $\mathcal N$ không compact, cũng không compact địa phương.
>
> **Liên phân số:** ánh xạ biến $(a_1;a_2;a_3;\ldots)$, với các số nguyên $a_i\ge1$, thành $$\dfrac{1}{a_1+\dfrac{1}{a_2+\dfrac{1}{a_3+\cdots}}}$$ là một phép đồng phôi từ cây vé lên tập các số vô tỉ nằm giữa $0$ và $1$.
>
> **Cuốn sách chỉ đường:** mọi không gian Ba Lan khác rỗng đều là ảnh của $\mathcal N$ qua một ánh xạ liên tục.

Cách đọc các ký hiệu: tập đếm được là tập xếp được thành danh sách. Tập ấy trù mật nếu gần mỗi điểm, muốn gần bao nhiêu cũng được, đều có một điểm của nó. $x_0$ là con số dành cho tầng đầu tiên. Nhiều sách đếm tầng từ $0$ và đánh số cửa là $0;1;2;\ldots$, tức là chỉ thay biển số trên cửa. Phân số lớn kia là cái máy chạy ngược: $a_1$ là số hình vuông của lần cắt đầu, $a_2$ là của lần cắt thứ hai.

Sách vở thường gọi $\mathcal N$ là "không gian Baire". Ở truyện sau, mấy chữ này lại mang nghĩa khác, nên ta cứ nói là cây vé. Một phần đóng, một phần mở hay một tập $G_\delta$ của không gian Ba Lan cũng là không gian Ba Lan.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Khả ly | Mục lục đến gần được mọi chỗ | Đi khắp một xứ lớn bằng một danh sách |
| Không gian Ba Lan | Thư viện có mục lục và ai cũng tới nơi | Những xứ thường gặp trong giải tích và xác suất |
| Cây vé $\mathcal N$ | Vé, cầu thang, hành lang vô tận | Một khuôn mẫu cho nhiều xứ |
| Phòng | Mọi vé có cùng đoạn đầu | Một tập vừa mở vừa đóng |
| Liên phân số | Cắt hình vuông từ băng giấy | Địa chỉ cho mỗi số vô tỉ |
| Vé có số cuối | Oliver ngồi trên đệm | Các phân số |
| Sách chỉ đường | Vùng nhỏ nằm trong vùng lớn | Mọi không gian Ba Lan là ảnh của cây vé |

## Thử nghĩ xem

1. Hai vé $1;2;3;1;1;1;\ldots$ và $1;2;4;1;1;1;\ldots$ cách nhau bao nhiêu? Có bao nhiêu vé cách vé thứ nhất chưa tới $\frac14$?
2. Tìm vé của $\frac5{13}$. Bạn có thể vẽ băng giấy ra nếu thích.
3. Một số có vé $3;3;3;3;\ldots$ Hãy chứng tỏ rằng $x=\frac1{3+x}$, rồi tìm $x$.

::: {.answers}
**Lời giải.** 1. Hai vé rẽ hai ngả ở tầng ba, tức là đi chung $2$ tầng, nên cách nhau $\frac14$. Các vé cách vé thứ nhất chưa tới $\frac14$ là mọi vé bắt đầu bằng $1;2;3$, và có vô số vé như thế. 2. $\frac{13}5$ gồm $2$ và còn lại $\frac35$, $\frac53$ gồm $1$ và còn lại $\frac23$, $\frac32$ gồm $1$ và còn lại $\frac12$, còn $\frac21$ đúng bằng $2$, không thừa gì. Vé là $2;1;1;2$. 3. Bỏ con số đầu đi, phần còn lại của vé vẫn là chính tấm vé ấy, nên phần còn lại bằng $x$ và $\frac1x=3+x$. Suy ra $x^2+3x=1$, và nghiệm dương là $x=\frac{\sqrt{13}-3}2\approx0{,}3028$.
:::

## Ghi chú lịch sử

**Một câu nửa đùa nửa thật.** Tên gọi "không gian Ba Lan" có từ năm 1949. Roger Godement thuộc nhóm các nhà toán học Pháp cùng ký tên chung là Nicolas Bourbaki trên những cuốn sách của họ. Đọc bộ sách tô pô của Kazimierz Kuratowski ở Warszawa, ông thấy ngành này mang ơn người Ba Lan nhiều đến chừng nào, bèn đề nghị lấy mấy chữ ấy làm cách gọi tắt. Về sau ông bảo đó là một câu đùa, mà thật ra cũng không hẳn là đùa. Cả nhóm coi là chuyện nghiêm túc, đưa vào sách in năm 1958, và từ đó ai cũng gọi như vậy.

*Nguồn: L. Maligranda và M. Terepeta, "75 lat nazwy przestrzeń polska", Antiquitates Mathematicae 18, 2024.*
