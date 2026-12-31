---
title: Căn phòng sau ngọn đèn
form: 2
quote: "Xoay tôi sang trái một chút. Không, bên trái của tôi cơ. Đấy, hỏng cả ngọn đồi rồi."
by: "Tay quay số hai"
---

Căn phòng sau ngọn đèn rộng bằng cái giường và ấm như lò bánh. Mà trong phòng có bếp lò thật, trên bếp có cái chảo, cạnh chảo là một hộp bánh quy, vì đã nhiều năm nay chưa tối nào bác giữ đèn ăn xong bữa. Trên bàn có một ngọn đèn Alice chưa thấy bao giờ. Đèn chỉ có ba sợi bấc, mỗi sợi gắn một tay quay.

"Ngọn đèn lớn ngoài kia thì nhãn bảo sao, nó làm vậy," bác giữ đèn nói. "Còn ngọn này, các cháu bảo sao cũng được. Nhưng bánh quy trước đã."

Bạn cần một hộp bánh quy (hoặc những dải giấy), một sợi chỉ, một cái chảo tròn và một chiếc máy tính bỏ túi. Những thứ còn lại bạn đều đã gặp ngoài xưởng thừng.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: bánh quy xếp hàng

Trong hộp có hai loại bánh. Bánh ngắn dài $1$, bánh dài thì dài $2$. Hãy xếp một hàng dài đúng $5$. Có bao nhiêu cách, nếu đổi thứ tự thì tính là cách khác? Đoán trước đã, rồi xếp ra cho đủ.

![Hình 1. Mọi hàng bánh dài 5, sắp theo số chiếc bánh. Bánh ngắn màu xanh, bánh dài màu cam.](figs/01-vi.svg)

Với độ dài $1,2,3,4,5$, số cách xếp là $1,2,3,5,8$. Đó là các nhãn của đèn thỏ, kể từ sợi số $1$. Nhìn chiếc bánh cuối là thấy vì sao. Nếu đó là bánh ngắn thì phía trước là một hàng dài $4$, nếu là bánh dài thì phía trước là một hàng dài $3$. Vậy số cách cho $5$ bằng số cách cho $4$ cộng số cách cho $3$.

Các ngọn đèn còn kể chuyện này theo cách khác. Hãy làm một ngọn đèn nhỏ cho một chiếc bánh: $x+x^2$. Sợi số $1$ là bánh ngắn, sợi số $2$ là bánh dài. Rồi nhân ngọn đèn này với chính nó. Mỗi ô kính ghép một chiếc bánh thứ nhất với một chiếc thứ hai, và số mũ của $x$ là độ dài của cả hai cộng lại. Vậy

$$(x+x^2)^2=x^2+2x^3+x^4$$

đếm các hàng có hai chiếc bánh: một hàng dài $2$, hai hàng dài $3$ và một hàng dài $4$. Lũy thừa bậc ba đếm các hàng ba chiếc, và cứ thế.

| Số bánh | $x$ | $x^2$ | $x^3$ | $x^4$ | $x^5$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 | 0 | 0 |
| 2 | 0 | 1 | 2 | 1 | 0 |
| 3 | 0 | 0 | 1 | 3 | 3 |
| 4 | 0 | 0 | 0 | 1 | 4 |
| 5 | 0 | 0 | 0 | 0 | 1 |
| Tất cả | 1 | 2 | 3 | 5 | 8 |

Bây giờ cộng mọi lũy thừa của $x+x^2$, bắt đầu từ $1$ cho hàng chưa có chiếc bánh nào. Đây là một chuỗi hình học, và ở các vạch $x$ gần $0$ thì tổng là $\frac1{1-(x+x^2)}$. Vậy phân số của đàn thỏ đếm được cả bánh quy. Giờ bỏ thêm vào hộp loại bánh thứ ba, dài $3$. Phân số nào đếm những hàng bánh này, và có bao nhiêu hàng dài $5$? (Lời giải nằm dưới phần câu đố.)

### Thí nghiệm thứ hai: cái chảo, sợi chỉ và một bước lùi

Quấn sợi chỉ đúng một vòng quanh cái chảo tròn rồi đo sợi chỉ. Đem chia cho bề rộng của chảo. Với cái chảo rộng $24$ xentimét, bạn sẽ đọc được $75$ hoặc $76$ xentimét, chia ra được $3{,}12$ hoặc $3{,}17$. Cái chảo biết số $\pi$, nhưng chưa được nổi hai chữ số thập phân. Một ngọn đèn có làm tốt hơn không?

Ở chuyện 6 có một tổng bằng $\frac\pi4$. Tổng ấy lấy từ đèn diện tích của ngọn đồi thoai thoải $\frac1{1+x^2}$. Ở đây ta gọi diện tích từ $0$ đến $x$ là $A(x)$:

$$A(x)=x-\frac{x^3}3+\frac{x^5}5-\frac{x^7}7+\cdots$$

Ở vạch $1$ ta được $\frac\pi4$, nhưng vạch $1$ là mép sáng, và các phần góp ở đó là $1,\frac13,\frac15,\frac17$. Chúng nhỏ đi chậm đến mức muốn sai không quá một phần triệu thì phải thắp chừng một triệu sợi bấc. Vào sâu trong vòng sáng thì khác. Ở vạch $\frac15$, mỗi phần góp nhỏ hơn một phần hai mươi phần góp đứng trước. Và có một quy tắc đưa ta từ mép sáng vào trong:

$$\frac\pi4=A(1)=4\,A\!\left(\tfrac15\right)-A\!\left(\tfrac1{239}\right)$$

Vì sao quy tắc này đúng thì ở đây ta chưa chứng minh. Ta tạm tin, chương sau mới có đủ dụng cụ. Nhưng bạn có thể thử. Các phần góp ở $\frac15$ là $0{,}2$, rồi $-0{,}0026667$, rồi $0{,}0000640$, rồi $-0{,}0000018$. Với $A\!\left(\frac1{239}\right)$ thì một sợi bấc là đủ, $0{,}0041841$. Lấy bốn lần tổng thứ nhất, trừ đi số này, rồi nhân kết quả với bốn.

| Số sợi đang cháy | $4A(1)$, ở mép sáng | dùng vạch $\frac15$ và $\frac1{239}$ |
|---:|---:|---:|
| 1 | 4,000 | 3,183264 |
| 2 | 2,667 | 3,140597 |
| 3 | 3,467 | 3,141621 |
| 4 | 2,895 | 3,141592 |

![Hình 2. Ngọn đồi thoai thoải. Cả diện tích từ 0 đến 1 bằng bốn lần phần màu xanh, bớt đi một dải rất mỏng ở vạch 0.](figs/02-vi.svg)

Số đúng, làm tròn, là $3{,}141593$. Bốn sợi bấc thêm một sợi nữa đã thắng xa sợi chỉ, chỉ vì có người chịu lùi khỏi mép sáng một bước. Người ấy là John Machin. Một cuốn sách in năm 1706 kể rằng ông đã tính $\pi$ theo cách này đến hơn $100$ chữ số thập phân. Năm 1873, William Shanks công bố $707$ chữ số tính bằng chính quy tắc ấy, sau nhiều năm làm việc. Về sau người ta phát hiện ông bỏ sót, và chỉ $527$ chữ số đầu là đúng.

### Thí nghiệm thứ ba: ngọn đèn gắn tay quay

Ngọn đèn trên bàn cho $c_0+c_1x+c_2x^2$, và chính bạn xoay ba cái nhãn. Trên bức tường phía sau, ngọn đồi thoai thoải $\frac1{1+x^2}$ được vẽ bằng nét đứt. *Hãy xoay các tay quay sao cho ở mọi vạch từ $-1$ đến $1$, chấm sáng cách ngọn đồi nhiều nhất $\frac1{10}$ gang.* Trước khi bắt đầu, đoán xem: những nhãn nào làm được?

Trên màn hình, mỗi tay quay là một thanh trượt, và dưới bức tường ghi khoảng cách lớn nhất. Nút "Nhãn của ngọn đồi" đặt ba nhãn đầu tiên của ngọn đèn thật. Tới đích rồi thì thử xem có đến gần được $\frac1{20}$ gang không.

::: {.play #lamp-handles}
![Hình 3. Ngọn đồi (nét đứt) và ánh sáng của đèn khi các nhãn là 1, 0, −1. Ở giữa thì rất khớp, còn ở vạch −1 và 1 thì cách nhau nửa gang.](figs/03-vi.svg)

Trên giấy: ở các vạch $0$; $0{,}25$; $0{,}5$; $0{,}75$ và $1$, ngọn đồi cao $1$; $0{,}94$; $0{,}8$; $0{,}64$ và $0{,}5$, bên trái cũng vậy. Chọn ba nhãn, tính năm độ cao của đèn bạn, rồi tìm chỗ chênh nhiều nhất. Với $1,0,-1$ thì các độ cao là $1$; $0{,}94$; $0{,}75$; $0{,}44$ và $0$, nên ở vạch $1$ bạn lệch $0{,}5$. Nếu nhãn của sợi số $1$ khác $0$ thì tính cả các vạch bên trái. Hãy đổi từng nhãn một.
:::

## Câu đố

Câu 1 đến 4 ôn lại các chuyện. Câu 5 đến 8 cần một ý. Câu 9 khó.

1. Bốn ngọn đèn có nhãn ở sợi số $n$, kể từ sợi số $1$, lần lượt là $n^2$, rồi $5^n$, rồi $\frac1{(-2)^n}$, rồi $\frac1{n^n}$. Bán kính của mỗi ngọn là bao nhiêu? (Chuyện 1.)
2. Dây thừng chăng ở vạch $0{,}8$, khách đứng trước ngọn đèn đầu tiên, tức đèn cho $\frac1{1-x}$. Ai cũng đứng trong khoảng từ $-0{,}8$ đến $0{,}8$. Bao nhiêu sợi bấc là đủ để không ai thiếu quá một sợi tóc, tức $\frac1{1000}$ gang? (Chuyện 2. Được dùng máy tính.)
3. Người ta đo đường cong $\frac{x^2}{1-x^3}$ ở vạch $0$. Đạo hàm cấp $8$ là bao nhiêu, và đạo hàm cấp $9$? Đừng tính một đạo hàm nào cả. (Chuyện 3 và 4.)
4. Hãy tính nhẩm $\sqrt{99}$ đến năm chữ số thập phân. (Chuyện 5. Số $100$ ở ngay gần.)
5. Trên các sợi bấc $0,1,2,\ldots$ của một ngọn đèn treo các chữ số của $\pi$: $3,1,4,1,5,9,2,6,\ldots$. Ở vạch $0{,}1$, đèn chỉ số nào? Và bán kính của đèn là bao nhiêu? (Chuyện 1. Các chữ số của $\pi$ không kết thúc bằng toàn số không.)
6. Tổng $\frac13+\frac49+\frac9{27}+\frac{16}{81}+\cdots$, với số hạng thứ $n$ là $\frac{n^2}{3^n}$, bằng bao nhiêu? (Chuyện 3. Lấy độ dốc của ngọn đèn đầu tiên, nhân với $x$, rồi làm lại lần nữa.)
7. Xét tổng $1+\frac12-\frac13-\frac14+\frac15+\frac16-\frac17-\frac18+\cdots$. Đó là diện tích từ $0$ đến $1$ dưới đường cong nào? (Chuyện 3 và 6.)
8. Một con xúc xắc cũng là một ngọn đèn: $x+x^2+x^3+x^4+x^5+x^6$, mỗi mặt một sợi bấc. Hai con xúc xắc cho tổng $7$ theo bao nhiêu cách, và con số ấy nằm ở đâu? Bây giờ lấy hai con xúc xắc lạ. Một con có các mặt $1,2,2,3,3,4$, con kia có các mặt $1,3,4,5,6,8$. Hãy so mọi tổng của chúng với hai con xúc xắc thường. (Chuyện 7.)
9. Có một ngọn đèn đọc được ở mọi vạch trên đời. Ở các vạch $1,\frac12,\frac13,\frac14,\ldots$, lần nào đèn cũng chỉ $5$ gang. Ở vạch $7$, đèn chỉ bao nhiêu? (Chuyện 2 và 3. Hãy nhìn vạch $0$ trước.)

::: {.answers}
**Lời giải.**

1. $1$, $\frac15$, $2$ và $\infty$. Với ba ngọn đầu, tỉ số các nhãn tiến về $1$, $5$ và $\frac12$ (xét độ lớn). Với ngọn cuối, lấy căn bậc $n$ thì được $\frac1n$, tiến về $0$.
2. Chỗ tệ nhất là gần vạch $0{,}8$. Sau $k$ sợi bấc, phần còn thiếu nhiều nhất là $\frac{0{,}8^k}{0{,}2}$. Với $k=38$ thì bằng $0{,}00104$, với $k=39$ thì bằng $0{,}00083$. Vậy $39$ sợi là đủ.
3. $\frac{x^2}{1-x^3}=x^2+x^5+x^8+\cdots$. Nhãn của sợi số $8$ là $1$, nên đạo hàm cấp $8$ là $8!=40\,320$. Sợi số $9$ tắt, nên đạo hàm cấp $9$ là $0$.
4. $\sqrt{99}=10\left(1-\frac1{100}\right)^{\frac12}\approx10\left(1-\frac1{200}-\frac1{80\,000}\right)=9{,}949875$. Giá trị đúng là $9{,}949874\ldots$.
5. Ở vạch $0{,}1$, sợi số $n$ góp đúng chữ số thứ $n$ sau dấu phẩy, nên đèn chỉ $\pi$. Bán kính là $1$. Không chữ số nào lớn hơn $9$, nên khi $|x|<1$ các phần góp nhiều nhất là $9|x|^n$, và ta đọc được đèn. Ở vạch $1$, các phần góp chính là các chữ số. Chúng không tiến về $0$, vì $\pi$ không phải là phân số, nên không bao giờ kết thúc bằng toàn số không. (Điều này ta cũng tạm tin đến chương sau.)
6. $\frac32$. Từ $\frac1{1-x}$ ta được $\frac x{(1-x)^2}$ với các nhãn $n$, rồi từ đó được $\frac{x(1+x)}{(1-x)^3}$ với các nhãn $n^2$. Ở $\frac13$, giá trị này là $\frac49\cdot\frac{27}8$.
7. Đèn độ dốc có các nhãn $1,1,-1,-1,1,1,\ldots$. Đó là đèn của ngọn đồi thoai thoải nhân với $1+x$. Vậy đường cong là $\frac{1+x}{1+x^2}$. Tổng này đứng yên: gộp các số hạng thành từng cặp thì các cặp đổi dấu luân phiên và nhỏ dần về $0$. Theo định lý Abel, tổng bằng diện tích, khoảng $1{,}132$.
8. Có $6$ cách. Bình phương của ngọn đèn là $x^2+2x^3+3x^4+4x^5+5x^6+6x^7+5x^8+\cdots+x^{12}$, và $6$ là nhãn của sợi số $7$. Hai con xúc xắc lạ có hai ngọn đèn $x+2x^2+2x^3+x^4$ và $x+x^3+x^4+x^5+x^6+x^8$. Nhân lại, ta được đúng đa thức ấy. Vậy tổng nào cũng có số cách bằng hệt như với xúc xắc thường.
9. $5$ gang. Ánh sáng không có bước nhảy, nên ở vạch $0$ đèn cũng chỉ $5$, và $c_0=5$. Giả sử còn nhãn khác $0$ nữa, và $c_m$ là nhãn đầu tiên như thế. Khi ấy đèn chỉ $5+x^m\left(c_m+c_{m+1}x+\cdots\right)$. Phần trong ngoặc cũng là một ngọn đèn. Ở vạch $0$ nó chỉ $c_m$, và nó không có bước nhảy, nên ở gần vạch $0$ nó khác $0$. Nhưng vậy thì với $n$ lớn, đèn không chỉ $5$ ở vạch $\frac1n$. Vậy mọi nhãn khác đều bằng $0$, và ở đâu đèn cũng chỉ $5$.

*Ba loại bánh quy.* Phân số là $\frac1{1-x-x^2-x^3}$, với các nhãn $1,1,2,4,7,13,24,\ldots$, mỗi nhãn bằng tổng ba nhãn đứng trước. Vậy có $13$ hàng dài $5$. Ở vạch $0{,}001$, trên tường hiện ra $1{,}001\,002\,004\,007\,013\,024\ldots$.

*Ngọn đèn gắn tay quay.* Đây là bốn cách đặt. Cột cuối chỉ xét các vạch từ $-0{,}3$ đến $0{,}3$.

| Các nhãn | Lệch nhiều nhất, $-1$ đến $1$ | Lệch nhiều nhất, $-0{,}3$ đến $0{,}3$ |
|---|---:|---:|
| $1;\ 0;\ 0$ | 0,500 | 0,083 |
| $1;\ 0;\ -1$ | 0,500 | 0,007 |
| $1;\ 0;\ -0{,}5$ | 0,086 | 0,038 |
| $0{,}95;\ 0;\ -0{,}5$ | 0,050 | 0,050 |

Điều bất ngờ là: xét trên cả đoạn sàn, các nhãn thật của ngọn đồi chẳng hơn gì một sợi bấc duy nhất. Chúng được đo ở vạch $0$, và ở gần vạch $0$ thì chúng thắng xa. Thêm sợi bấc cũng không giúp gì cho chúng ở vạch $1$. Tại đó ngọn đèn thật lần lượt chỉ $1$ rồi $0$, lúc nào cũng lệch nửa gang. Vậy phải biết mình muốn hỏi điều gì. Nếu số sợi bấc đã định sẵn, bộ nhãn tốt là bộ nhãn hợp với một đoạn sàn. Còn các nhãn của chuỗi lũy thừa thuộc về cái vạch dưới chân đèn, và thắp thêm sợi mới thì các nhãn cũ vẫn giữ nguyên.
:::

## Sổ tay của cả chương

Bác giữ đèn lật bánh rán, còn Alice chép cả chương vào một trang.

| Chuyện | Câu hỏi | Nhìn vào đâu | Được gì | Coi chừng |
|---|---|---|---|---|
| Hai vạch sơn | Đọc được đèn ở đâu? | $\left\vert\frac{c_{n+1}}{c_n}\right\vert$, hoặc các căn | Từ $-R$ đến $R$, ra ngoài thì không | Ở mép sáng, mỗi đèn một khác |
| Dây thừng | Một số sợi bấc có đủ cho mọi người? | Phần còn thiếu ở chỗ chăng dây | Đủ cho mọi vạch, nếu dây ở trong vòng sáng | Không đủ cho cả vòng sáng |
| Từng sợi bấc | Có được hỏi riêng từng sợi không? | $n$ đọ với $q^n$ | Độ dốc và diện tích, cùng một $R$ | Thử lại ở mép sáng |
| Đường cong | Đèn nào vẽ ra đường cong đã cho? | Các đạo hàm tại một vạch | $c_n=\frac{f^{(n)}(0)}{n!}$, nếu có đèn ấy | Thung lũng có ngọn đèn toàn số không |
| Tấm thảm | Lũy thừa một phần hai là gì? | Thừa số $\frac{a-n}{n+1}$ | $(1+x)^a$ khi $\vert x\vert<1$ | Số lớn thì phải đổi tỉ lệ trước |
| Hai chiếc ghế | Đi bộ tới mép có gặp đúng tổng? | Các tổng $s_n$ và trọng số | Có, nếu tổng đứng yên | Không có đường ngược lại |
| Cửa sổ | Hai ngọn đèn cùng nhau làm ra gì? | Các đường chéo | Tích, đến $R$ nhỏ hơn | Đừng nhân từng sợi một |

::: {.verse}
**Nội quy xưởng thừng**

| Bên này soi được bao xa,
| Bên kia cũng thế, hết là tối om.
| Đúng ngay mép sáng, phải dòm
| Từng đèn một, chớ gộp gom cả đoàn.
| Lùi vào một bước là an,
| Bấy nhiêu sợi đủ cho toàn đoạn đây.
| Muốn nhân, theo chéo mà xây,
| Dốc và diện tích cộng ngay trong vòng.
:::

## Cánh cửa tiếp theo

Bột bánh đặc quá, bác giữ đèn đi tìm nước. Bác đẩy bếp lò ra khỏi tường một chút, và sau đó lộ ra bốn vòi nước nằm cạnh nhau, xanh rỉ vì năm tháng. "Chúng vẫn ở đây từ xưa," bác nói. "Bác chẳng biết vặn ra thì được gì."

![Hình 4. Bức tường sau bếp lò. Trên vòi thứ nhất treo một tấm nhãn có năm con số.](figs/04-vi.svg)

Trên vòi thứ nhất treo một miếng thiếc. Alice lấy tay áo lau sạch rồi đọc: $1,\ 1,\ \frac12,\ \frac16,\ \frac1{24}$. Những số tiếp theo đã bị rỉ sét ăn mất, nhưng cô đoán được, vì mỗi số là số đứng trước chia cho $1$, rồi cho $2$, cho $3$, cho $4$. Ngọn đèn này đọc được ở mọi nơi, cô nghĩ. Và nếu hỏi từng sợi bấc về độ dốc của nó, thì lại được đúng ngọn đèn ấy.

Cô đặt tay lên vòi. Có những hàm số ai cũng dùng mà không đa thức nào làm ra được: sự tăng trưởng, logarit, những con sóng. Liệu có dựng được tất cả chỉ từ những ngọn đèn như thế, không cần gì khác không?
