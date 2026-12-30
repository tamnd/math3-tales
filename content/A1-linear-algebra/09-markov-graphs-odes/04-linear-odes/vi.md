---
title: Hai chiếc bình không giữ được bí mật
form: 2
quote: "Phút nào bình kia cũng xích lại gần tôi thêm một chút, mà phút nào cũng bớt vội đi một chút."
by: "Bình nguội, nói về bình nóng"
---

Bà Clara làm đèn, và bà có hai chiếc bình đồng không giấu nhau được chuyện gì. Bà nối chúng bằng một thanh đồng to. Bình này mà nóng thì chưa đầy một phút sau bình kia đã biết.

Bà rót nước $80$ độ vào bình thứ nhất, nước $20$ độ vào bình thứ hai, rồi bọc nỉ quanh cả hai để hơi nóng không thoát ra phòng. Xong xuôi bà dọn trà. Trên bàn có một cái tách thủy tinh xanh, là tách của bà, và một chiếc bánh mơ.

Chiều hôm ấy Oliver đang vui, nên cậu hứa một câu. Cậu sẽ không đụng đến bánh cho tới khi hai bình ấm đúng bằng nhau. Cậu hứa trước mặt mọi người, và cậu đã tính cả rồi. Lúc đầu, mỗi phút bình nóng mất $9$ độ. Mất đủ $30$ độ thì xuống tới $50$, vừa lúc bình kia lên tới đó. Vậy là ba phút hai mươi giây.

Sau ba phút hai mươi giây, bình thứ nhất còn $61$ độ, bình thứ hai mới $39$ độ. Cô bé Alice cắt một miếng bánh. Bao giờ mới đến lượt Oliver?

## Nhanh chừng nào, chứ không phải nhiều chừng nào

Oliver chỉ xem tốc độ một lần rồi dùng luôn cho cả quãng đường. Nhưng hai bình chênh nhau nhiều thì thanh đồng chuyển nhiệt nhanh, chênh ít thì chuyển chậm. Bà Clara đã đo thanh đồng của mình. Lúc nào nhiệt cũng chuyển sang với tốc độ bằng $0{,}15$ lần độ chênh mỗi phút. Nhiệt vừa sang được một ít thì độ chênh đã nhỏ hơn, và tốc độ cũng nhỏ hơn.

Gọi hai nhiệt độ là $T_1$ và $T_2$. Khi muốn nói một số đang thay đổi nhanh thế nào ngay lúc này, ta thêm một dấu phẩy ở trên. Ở đây đơn vị là độ mỗi phút. Đại lượng có dấu phẩy ấy gọi là **đạo hàm**. Thanh đồng cho ta

$$T_1'=-0{,}15\,(T_1-T_2),\qquad T_2'=0{,}15\,(T_1-T_2).$$

Bình này mất bao nhiêu thì bình kia được bấy nhiêu. Viết bằng ma trận thì được

$$\begin{pmatrix}T_1'\\T_2'\end{pmatrix}=\begin{pmatrix}-0{,}15&0{,}15\\0{,}15&-0{,}15\end{pmatrix}\begin{pmatrix}T_1\\T_2\end{pmatrix},\qquad\text{hay viết gọn}\qquad \mathbf x'=A\mathbf x.$$

Đó là một **hệ phương trình vi phân tuyến tính**. Trông thì giống quy tắc của các bể tắm trong truyện trước, nhưng ý nghĩa khác hẳn. Ở đó ma trận cho trạng thái kế tiếp, sau một lượt. Ở đây ma trận cho tốc độ ngay lúc này. Chẳng có thời điểm nào đứng sát sau một thời điểm khác, vì ở giữa bao giờ cũng còn một thời điểm nữa.

![Hình 1. Hai chiếc bình lúc đầu và sau năm phút. Mũi tên cho thấy thanh đồng chuyển đi nhiều hay ít nhiệt.](figs/01-vi.svg)

| Phút | Bình thứ nhất | Bình thứ hai | Độ chênh | Tốc độ của bình thứ nhất, độ mỗi phút |
|---:|---:|---:|---:|---:|
| 0 | 80,0 | 20,0 | 60,0 | −9,0 |
| 1 | 72,2 | 27,8 | 44,4 | −6,7 |
| 2 | 66,5 | 33,5 | 32,9 | −4,9 |
| 5 | 56,7 | 43,3 | 13,4 | −2,0 |
| 10 | 51,5 | 48,5 | 3,0 | −0,4 |
| 20 | 50,1 | 49,9 | 0,1 | −0,02 |

![Hình 2. Hai nhiệt độ và dự đoán của Oliver. Cậu đi thẳng theo tốc độ ban đầu, còn đường thật thì cong ngay từ đầu.](figs/02-vi.svg)

(Mỗi số trong bảng được làm tròn riêng.) Hãy xem phút đầu tiên. Lúc bắt đầu, tốc độ là $9$, nhưng hết phút ấy bình thứ nhất không xuống tới $71$. Bình chỉ xuống tới $72{,}2$, vì ngay trong phút ấy tốc độ đã giảm từ $9$ còn $6{,}7$.

Lúc nào tốc độ cũng khác, thế thì Alice lấy đâu ra những con số này?

## Mức giữa và độ lệch

Cô không nhìn hai chiếc bình nữa. Cô nhìn mức giữa của hai nhiệt độ, và xem mỗi bình lệch khỏi mức giữa bao nhiêu:

$$\begin{pmatrix}80\\20\end{pmatrix}=50\begin{pmatrix}1\\1\end{pmatrix}+30\begin{pmatrix}1\\-1\end{pmatrix}.$$

Phần thứ nhất là hai bình cùng $50$ độ. Không chênh nhau thì không có gì chảy, nên phần này giữ nguyên mãi mãi. Phần thứ hai chỉ gồm độ lệch. Thanh đồng làm phần này nhỏ dần nhưng không đổi dạng: bên này cộng bao nhiêu thì bên kia trừ bấy nhiêu, lúc nào cũng vậy. Thế là phần này chỉ cần một con số, gọi là $y$, và con số ấy tuân theo

$$y'=-0{,}3\,y.$$

Vì sao là $0{,}3$? Bình thứ nhất đi xuống với tốc độ $0{,}15$ lần độ chênh mỗi phút, bình thứ hai đi lên cũng nhanh như thế. Cả hai cùng thu hẹp độ chênh, mỗi phút $0{,}3$ lần chính độ chênh ấy, mà $y$ là một nửa độ chênh.

Bây giờ hãy chia một phút thành một nghìn khoảnh khắc. Trong mỗi khoảnh khắc $y$ mất đi khoảng $0{,}3$ phần nghìn của chính mình, tức là được nhân với $0{,}9997$. Nhân một nghìn lần như thế thì được $0{,}9997^{1000}\approx0{,}741$. Chia càng nhỏ thì càng gần tới một số viết là $e^{-0{,}3}$, với $e=2{,}718\ldots$ Phút sau lại nhân với đúng thừa số ấy, và sau $t$ phút thì thừa số là $e^{-0{,}3t}$. Cũng như vậy, $y'=\lambda y$ luôn cho ta

$$y(t)=y(0)\,e^{\lambda t}.$$

Thử với một phút: $30\cdot0{,}741\approx22{,}2$, nên bình thứ nhất ở $50+22{,}2=72{,}2$ độ, đúng như trong bảng. Vậy trạng thái của cả bàn trà là

$$\mathbf x(t)=50\begin{pmatrix}1\\1\end{pmatrix}+30\,e^{-0{,}3t}\begin{pmatrix}1\\-1\end{pmatrix}.$$

![Hình 3. Trạng thái ban đầu là tổng của hai mũi tên. Mũi tên xanh đứng yên, mũi tên cam ngắn dần.](figs/03-vi.svg)

Hai mũi tên ấy là hai vector riêng của $A$, ứng với các trị riêng $0$ và $-0{,}3$. Đây không phải chuyện may mắn. Nếu $A\mathbf v=\lambda\mathbf v$ thì một trạng thái nằm dọc theo $\mathbf v$ có tốc độ cũng dọc theo $\mathbf v$, nên không bao giờ rời đường thẳng của mình, và trên đường thẳng ấy cả hệ chỉ còn là một con số. Bắt đầu từ đâu cũng làm đúng ba việc: tách điểm xuất phát theo các vector riêng, cho mỗi phần tự chạy với $e^{\lambda t}$, rồi cộng các phần lại. Được phép cộng vì quy tắc là tuyến tính: tốc độ của một tổng bằng tổng các tốc độ.

Còn chiếc bánh? Độ chênh là $60e^{-0{,}3t}$. Cứ $2{,}31$ phút độ chênh lại vơi một nửa, mà nửa của một cái gì thì vẫn là một cái gì.

::: {.verse}
**Lời hứa**

| Thề rằng chưa đụng bánh đâu,
| Bao giờ hai số bằng nhau mới xơi.
| Sáu mươi, một nửa đi rồi,
| Còn ba mươi nữa, lại rơi nửa phần.
| Cứ đi từng nửa dần dần,
| Đường còn một chút, chẳng lần nào qua.
| Bà Clara hỏi cả nhà:
| Chênh bao nhiêu nữa mới là hết chênh?
:::

Nhiệt kế của bà Clara chia đến một phần mười độ. Sau $21{,}4$ phút, độ chênh nhỏ hơn một vạch, và chẳng ai còn đo thấy được. Theo công thức thì hai bình không bao giờ bằng nhau. Trong bếp thì hai bình bằng nhau kể từ lúc không ai phân biệt nổi nữa. Oliver bảo chưa thấy bài toán nào hợp lẽ đến thế, rồi lấy hai miếng bánh.

## Lá trà biết đường

Hai nhiệt độ là hai con số, và hai con số là một điểm trong mặt phẳng. Vậy cả bàn trà lúc này là một điểm, và trong khi trà nguội thì điểm ấy di chuyển. Ở mỗi điểm, ma trận cho biết đi nhanh thế nào và về phía nào. Alice vẽ điều đó thành những mũi tên nhỏ ở nhiều điểm, và tờ giấy trông như mặt ao có dòng nước. Thả một lá trà xuống điểm xuất phát, lá trà sẽ trôi theo các mũi tên và cho ta xem mọi chuyện sắp xảy ra.

![Hình 4. Mọi điểm xuất phát cùng một lúc. Đường nào cũng đi thẳng tới đường hai nhiệt độ bằng nhau, và càng tới gần càng chậm.](figs/04-vi.svg)

Tấm bản đồ này gọi là **chân dung pha**. Bản đồ cho thấy đường đi của từng lá trà, nhưng không cho biết giờ giấc. Hai chiếc bình có thể dừng ở bất cứ điểm nào trên cả một đường thẳng, vì có một trị riêng bằng $0$. Hai đường đi không bao giờ cắt nhau, vì mũi tên ở một điểm chỉ phụ thuộc vào điểm ấy, nên lá trà ở đó chỉ có một lối đi.

## Bốn chiếc đĩa

Bà Clara bảo không phải thứ gì trong xưởng của bà cũng chịu yên như vậy, rồi bày lên bàn bốn chiếc đĩa. Trong mỗi đĩa, lá trà trôi theo một ma trận khác nhau, và ở giữa là trạng thái $\mathbf 0$, nơi không có gì chuyển động.

![Hình 5. Bốn chân dung pha. Các đường đứt nét trong hai hình đầu là đường của các vector riêng, trên mỗi đường có ghi trị riêng.](figs/05-vi.svg)

| Đĩa | Ma trận | Trị riêng | Lá trà đi thế nào |
|---|---|---|---|
| Điểm yên ngựa | $\begin{pmatrix}1&1\\4&1\end{pmatrix}$ | $3$ và $-1$ | Lại gần theo một đường, rồi bị cuốn đi theo đường kia |
| Nút | $\begin{pmatrix}-2&1\\1&-2\end{pmatrix}$ | $-1$ và $-3$ | Vào giữa, đoạn cuối thường đi theo đường chậm hơn |
| Tiêu điểm (xoắn ốc) | $\begin{pmatrix}-1&-4\\1&-1\end{pmatrix}$ | $-1\pm2i$ | Vừa quay quanh điểm giữa vừa đi vào |
| Tâm | $\begin{pmatrix}0&1\\-4&0\end{pmatrix}$ | $\pm2i$ | Quay mãi và lần nào cũng về đúng chỗ cũ |

Lý do nằm trong $e^{\lambda t}$. Nếu $\lambda$ âm thì số này tắt dần, nếu $\lambda$ dương thì số này lớn mãi. Nếu trong $\lambda$ có phần chứa $i$, tức số có $i^2=-1$ ở Chương 8, thì trong các vector riêng cũng có $i$. Trên mặt giấy không còn mũi tên nào giữ được phương của mình, nên lá trà phải quay. Phần thực của $\lambda$ quyết định đi vào hay đi ra, còn số đứng trước $i$ quyết định quay nhanh hay chậm. Nếu cả hai trị riêng của một nút đều dương thì mọi mũi tên quay ngược lại, và lá trà chạy ra ngoài.

## Một ngọn đèn cần hai con số

Chiếc đĩa thứ tư trông như trò chơi, cho đến khi có người chạm phải ngọn đèn treo trên bàn. Đèn đung đưa qua lại. Trạng thái của một ngọn đèn là gì? Oliver nói là chỗ của đèn. Nhưng ở chỗ thấp nhất, có lúc đèn đang sang trái, có lúc đang sang phải, và hai trường hợp ấy có tương lai khác nhau. Phải biết cả vị trí $x$ lẫn vận tốc $v$.

Thế là mọi thứ khớp vào nhau. Vị trí thay đổi theo vận tốc. Vận tốc thay đổi vì có lực kéo đèn về, đèn càng ở xa thì lực kéo càng mạnh. Nếu đèn chỉ đung đưa nhẹ thì lực kéo gần như bằng một số cố định nhân với độ lệch. Với ngọn đèn này

$$\begin{aligned}x'&=v\\v'&=-4x\end{aligned}\qquad\text{nên}\qquad\begin{pmatrix}x\\v\end{pmatrix}'=\begin{pmatrix}0&1\\-4&0\end{pmatrix}\begin{pmatrix}x\\v\end{pmatrix}.$$

Đó chính là ma trận của chiếc đĩa thứ tư. Nếu thả đèn từ chỗ lệch $10$ xentimét thì $x=10\cos2t$, với $t$ tính bằng giây, và sau $3{,}14$ giây đèn trở về chỗ cũ. Cosin là tọa độ thứ nhất của một điểm đi vòng quanh đường tròn bán kính $1$, nên cứ đi qua đi lại giữa $1$ và $-1$. Một vòng dài $2\pi\approx6{,}28$, và $2t$ đi hết một vòng khi $t$ là $3{,}14$. Hễ lực kéo về bằng một số cố định nhân với độ lệch thì đều tính được như thế: chỉ cần đặt cho vận tốc một chữ riêng.

![Hình 6. Ngọn đèn, vị trí theo thời gian, và đường đi trong mặt phẳng vị trí và vận tốc. Bốn con số đánh dấu cùng bốn thời điểm. Đèn được vẽ lắc rộng hơn thật. Trục vận tốc chia nhỏ hơn, nên vòng dài của chiếc đĩa thứ tư ở đây trông tròn.](figs/06-vi.svg)

## Khi nào cách này không dùng được

Nếu tháo lớp nỉ ra, căn phòng $10$ độ cũng tham gia và kéo cả hai bình về $10$ độ. Trong phương trình xuất hiện một hằng số, mà $\mathbf x'=A\mathbf x$ thì không có hằng số nào. Nhưng chỉ cần tính từ chỗ dừng mới. Nếu đo xem mỗi bình ấm hơn căn phòng bao nhiêu độ thì các số đo ấy lại tuân theo một hệ kiểu cũ, và trà nguội dần về $10$ độ.

![Hình 7. Vẫn hai bình ấy khi không bọc nỉ. Hai bình vẫn tiến lại gần nhau, rồi cùng nguội theo căn phòng.](figs/07-vi.svg)

Gay hơn là khi một thứ lớn lên theo bình phương của chính nó, $x'=x^2$. Lúc ấy xuất phát gấp đôi không cho kết quả gấp đôi, nên không được tách điểm xuất phát thành nhiều phần rồi cộng lại. Hãy xem một thứ như thế lớn lên từ $x=1$. Sau nửa phút đã là $2$, thêm một phần tư phút nữa là $4$, thêm một phần tám phút nữa là $8$. To gấp đôi thì vội gấp đôi. Cộng tất cả những khoảng thời gian ấy lại cũng không quá một phút, nên chưa hết phút đầu, thứ ấy đã vượt qua mọi con số. Không hệ tuyến tính nào làm được như thế.

## Con đường đã đi

![Hình 8. Từ một tốc độ đến cả tương lai.](figs/08-vi.svg)

Lần này Oliver làm thơ, trên giấy còn dính vụn bánh:

::: {.verse}
**Muốn biết trà ra sao**

| Bảng chỉ cho tốc độ,
| Không nói đi bao xa.
| Lấy ngay điểm xuất phát,
| Theo hướng riêng tách ra.
|
| Phần âm thì tắt lịm,
| Phần dương cứ lớn thêm,
| Số 0 thì nằm lì,
| Phần ảo quay ngày đêm.
|
| Mỗi phần cho tự chạy
| Đúng số phút ta cần,
| Rồi cộng chung tất cả,
| Không sót một bước chân.
:::

Cách ấy hay, nhưng mỗi vị khách mang đến một cặp nhiệt độ khác là Alice phải làm lại từ đầu: tách, cho chạy, cộng. Giáo sư Abel lắng nghe tiếng đồng hồ trên tháp. Đồng hồ không hỏi ai bắt đầu từ đâu. Vặn kim đi năm phút thì ai cũng muộn thêm năm phút. Có chiếc máy nào như thế cho trà không, chỉ một ma trận mà cho biết trà lúc 5 phút, dù bắt đầu ở đâu?

## Bí mật toán học

> **Hệ tuyến tính:** $\mathbf x'=A\mathbf x$ với ma trận hằng $A$ cỡ $n\times n$ và điểm xuất phát $\mathbf x(0)=\mathbf x_0$. Ma trận cho biết tốc độ ở mỗi trạng thái.
>
> **Nghiệm dọc theo vector riêng:** nếu $A\mathbf v=\lambda\mathbf v$ thì $\mathbf x(t)=e^{\lambda t}\mathbf v$ là một nghiệm.
>
> **Mọi nghiệm:** nếu $\mathbf v_1,\dots,\mathbf v_n$ là một cơ sở gồm các vector riêng và $\mathbf x_0=c_1\mathbf v_1+\dots+c_n\mathbf v_n$ thì nghiệm duy nhất là $\mathbf x(t)=c_1e^{\lambda_1t}\mathbf v_1+\dots+c_ne^{\lambda_nt}\mathbf v_n$.
>
> **Hai số, trị riêng phức:** nếu một ma trận thực $2\times2$ có trị riêng $a\pm bi$ với $b\ne0$ thì mỗi nghiệm quay quanh $\mathbf 0$. Một vòng quay hết thời gian $2\pi/|b|$, và sau mỗi vòng trạng thái được nhân với $e^{2\pi a/|b|}$.

Các số $c_1,\dots,c_n$ cho biết trong điểm xuất phát có bao nhiêu phần của từng vector riêng. Chữ $i$ là số có $i^2=-1$. Nếu ma trận không có đủ vector riêng để lập cơ sở thì câu thứ ba chưa dùng được, và truyện sau sẽ giúp ta.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\mathbf x'=A\mathbf x$ | Thanh đồng chuyển nhiệt mỗi lúc một chậm | Mô tả một sự thay đổi không lúc nào ngừng |
| Nghiệm dọc theo vector riêng | Độ lệch nhỏ dần mà không đổi dạng | Biến cả hệ thành những con số đứng riêng từng cái |
| Tách, cho chạy, cộng | Mức giữa và độ lệch | Biết trạng thái ở mọi thời điểm |
| Chân dung pha | Lá trà trong đĩa | Nhìn mọi điểm xuất phát cùng một lúc |
| Vị trí và vận tốc | Ngọn đèn đang đi xuống | Biến dao động thành một hệ |

## Thử nghĩ xem

1. Trong một thí nghiệm khác, hai bình bắt đầu ở $60$ và $40$ độ. Phần nào khác với bàn trà của bà Clara, phần nào giống?
2. Có đúng là độ chênh $30$ độ cần thời gian lâu hơn để xuống còn $15$ độ, so với độ chênh $20$ độ xuống còn $10$ độ không?
3. Ở điểm yên ngựa, phần lớn lá trà cuối cùng đều bị cuốn đi. Có điểm xuất phát nào mà từ đó lá trà vào được giữa không?

::: {.answers}
**Lời giải.** 1. Mức giữa vẫn là $50$, thời gian để còn một nửa vẫn như cũ. Chỉ có phần thứ hai nhỏ hơn: $10$ thay cho $30$. Sau năm phút, bình thứ nhất ở $52{,}2$ độ. 2. Không. Độ chênh nào cũng cần $2{,}31$ phút để còn một nửa, dù lớn hay nhỏ. 3. Có, đó là các điểm nằm đúng trên đường của trị riêng $-1$. Chỉ cần lệch sang bên một chút là lạc đường, vì khi ấy điểm xuất phát có lẫn một phần nhỏ của vector riêng kia, và phần ấy lớn dần.
:::

## Ghi chú lịch sử

**Một vị quan nghiên cứu hơi nóng.** Joseph Fourier là con một người thợ may ở Auxerre. Năm 1798 ông theo Napoléon sang Ai Cập, về sau ông làm tỉnh trưởng ở Grenoble. Ngoài việc quan, ông nghiên cứu cách nhiệt truyền trong vật rắn. Ngày 21 tháng 12 năm 1807, công trình của ông được đọc ở Paris. Lagrange và Laplace phản đối một điểm: Fourier viết các hàm số thành tổng của những sin và cosin. Cuốn sách của ông về lý thuyết nhiệt ra đời năm 1822. Trong một thanh kim loại bọc kín, một sóng nhiệt như thế giữ nguyên dạng và chỉ nhỏ dần, mỗi sóng theo tốc độ riêng, giống như độ lệch trong phép tính của Alice.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Jean Baptiste Joseph Fourier", MacTutor.*
