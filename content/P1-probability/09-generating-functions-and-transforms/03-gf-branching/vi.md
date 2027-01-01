---
title: Dòng họ có tắt không?
form: 2
quote: "Tôi là người cuối cùng của nhà Quince có cái mũi này. Còn họ Quince thì vẫn đông lắm."
by: "Ada Quince, nói với người thợ vẽ chân dung"
---

Trang đầu cuốn gia phả chỉ có một cái tên, Augustus Quince, và một vết mứt mận. Trang thứ hai ghi hai người con của ông, trang thứ ba ghi con của họ, cứ thế tiếp mãi. Mỗi trang là một đời: những ai sinh ra ở đời ấy và mang tiếp họ này. Trang cuối cùng để trắng, và gia đình muốn hỏi phải đóng thêm bao nhiêu trang nữa.

Hôm thứ Tư, ông giữ kho đặt cuốn sách lên bàn. Oliver nhìn trang giấy trắng rồi im lặng hẳn đi. Cậu có mang theo một dải ruy băng đen, phòng khi hôm ấy có một dòng họ kết thúc. Chẳng ai đau đớn gì vì chuyện này. Người của một dòng họ đã tắt vẫn sống tiếp dưới những họ khác, vẫn đến uống trà như trước. Nhưng một cuốn sách kết thúc thì cũng nên có một dải ruy băng.

Liệu một ngày nào đó có một trang để trắng, và từ đó về sau không còn cái tên nào nữa? Khả năng ấy lớn đến đâu?

![Hình 1. Cuốn gia phả hôm thứ Tư. Oliver đã chuẩn bị sẵn dải ruy băng.](figs/01-vi.svg)

## Một phần tư, một phần tư và một nửa

Trước hết ta cần một mô hình. Ông giữ kho dò lại các trang cũ của cuốn này và nhiều cuốn khác. Cứ $100$ người mang họ thì khoảng $25$ người không có con nào mang tiếp họ ấy, $25$ người có một con, và $50$ người có hai con. Vậy với mỗi người mang họ, ta lấy các xác suất sau:

| Số con mang tiếp họ | 0 | 1 | 2 |
|---|---:|---:|---:|
| Xác suất | $\frac14$ | $\frac14$ | $\frac12$ |

Ta cũng giả thiết rằng trang nào cũng theo đúng bảng này, và số con của mỗi người không phụ thuộc vào những người khác. Kỳ vọng là $0\cdot\frac14+1\cdot\frac14+2\cdot\frac12=1{,}25$. Tính trung bình, trang sau có nhiều tên hơn trang trước một phần tư. Trên móc áo của truyện 9.1, nơi giá trị $k$ treo ở mấu có thừa số $s^k$, bảng này là

$$G(s)=\tfrac14+\tfrac14s+\tfrac12s^2$$

Người nào cũng sinh một số con ngẫu nhiên: chuyện như thế gọi là **quá trình phân nhánh**. Khi không còn ai mang họ, sách toán nói quá trình **tuyệt chủng**, người ta thường nói dòng họ tuyệt tự, còn ở đây ta chỉ nói là dòng họ tắt.

![Hình 2. Bốn trang đầu. Barnaby không có con, nhánh của ông dừng ở đó. Trang cuối có chữ mang ba cái tên.](figs/02-vi.svg)

::: {.verse}
**Bốn trang đầu**

| Cụ Quince sinh được hai người,
| Barnaby chỉ nuôi chơi vẹt già.
| Mary Lou lại sinh ra
| Ada chị cả, tiếp là chú Ben.
| Trang sau ba cái tên chen,
| Sang trang giấy trắng, chưa quen mặt người.
:::

## Oliver buộc dải ruy băng

Trước khi đọc tiếp, bạn hãy đoán thử. Tính trung bình, trang sau đông hơn trang trước. Vậy dòng họ có an toàn không? Hay sớm muộn gì cũng tắt?

Oliver đoán là tắt. "Trang nào cũng có thể là trang cuối," cậu bảo, "mà số trang thì vô tận. Vậy thế nào cũng có ngày ấy." Rồi cậu buộc dải ruy băng quanh cuốn sách.

Nghe rất có lý. Nếu trang nào cũng nguy hiểm như nhau thì đúng là như vậy. Nhưng hãy xem một trang có mười cái tên. Trang sau chỉ trắng khi cả mười người đều không có con mang tiếp họ, và xác suất của chuyện này là mười thừa số $\frac14$ nhân với nhau, chưa đến một phần triệu. Trang ngắn thì mối nguy lớn, trang dài thì mối nguy gần như biến mất. Một dãy vô tận những mối nguy nhỏ đi nhanh như thế không nhất thiết dẫn tới một kết cục chắc chắn. Vậy ta phải tính.

## Hỏi những đứa con

Bắt đầu từ việc nhỏ. Gọi $q_1$ là xác suất để dòng họ tắt trong vòng một trang sau Augustus. Chuyện này xảy ra khi ông không có con, nên $q_1=\frac14$.

Giờ đến hai trang. Gọi $q_2$ là xác suất để dòng họ tắt trong vòng hai trang sau ông. Ta không lần theo mọi gia đình có thể có. Ta chỉ hỏi Augustus có mấy con:

| Số con | Xác suất | Khi ấy phải xảy ra điều gì | Gộp lại |
|---:|---:|---|---:|
| 0 | $\frac14$ | Không cần gì nữa, dòng họ đã tắt | $\frac14$ |
| 1 | $\frac14$ | Nhánh của người con này tắt trong một trang: $q_1$ | $\frac14\cdot\frac14=\frac1{16}$ |
| 2 | $\frac12$ | Cả hai nhánh tắt trong một trang: $q_1\cdot q_1$ | $\frac12\cdot\frac1{16}=\frac1{32}$ |

Ở hàng cuối ta được phép nhân, vì hai người con chẳng ảnh hưởng gì đến nhau. Tổng là $\frac{8+2+1}{32}=\frac{11}{32}$, chừng $0{,}344$.

Hãy nhìn lại điều ta vừa tính: $\frac14+\frac14q_1+\frac12q_1^2$. Đó là móc áo của ta, với $q_1$ thay vào chỗ của $s$. Và cứ thế mà đi tiếp. Mỗi người con của Augustus mở đầu một gia đình cùng loại, chỉ muộn hơn một trang. Nếu $q_r$ là xác suất để dòng họ tắt trong vòng $r$ trang thì $k$ nhánh cùng tắt trong vòng $r$ trang với xác suất $q_r^k$. Đó chính là thừa số của mấu $k$ khi $s=q_r$. Vậy

$$q_{r+1}=G(q_r)$$

Cho đến lúc này, $s$ chỉ có việc giữ các tấm thẻ tách rời. Giờ một xác suất ngồi vào chỗ của $s$, và móc áo chạy như một cỗ máy: đưa vào xác suất cho $r$ trang, lấy ra xác suất cho thêm một trang nữa.

| Số trang sau Augustus | 1 | 2 | 3 | 4 | 5 | 10 | 20 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xác suất dòng họ đã tắt | 0,250 | 0,344 | 0,395 | 0,427 | 0,448 | 0,489 | 0,499 |



## Cầu thang

Dãy số này đi về đâu? Ta vẽ đường cong của $G$, và vẽ thêm đường thẳng chéo gồm những điểm có độ cao bằng đúng $s$. Xuất phát từ $0$. Đi thẳng lên đường cong: độ cao ở đó là $q_1$. Đi ngang sang đường thẳng, và độ cao ấy thành giá trị $s$ tiếp theo. Lại đi lên đường cong: $q_2$. Đó là một cầu thang nằm giữa đường cong và đường thẳng.

![Hình 3. Cầu thang. Đi lên đến đường cong, đi ngang đến đường thẳng. Càng gần chỗ gặp đầu tiên, bậc càng nhỏ. Các dấu q₁, q₂ và q₃ cho biết ba bậc đầu cao tới đâu.](figs/03-vi.svg)

Cầu thang dẫn tới chỗ đường cong gặp đường thẳng, tức là một giao điểm của hai đường. Ở đó $G(s)=s$, tức là đưa gì vào thì cỗ máy trả lại đúng cái ấy:

$$\tfrac12s^2-\tfrac34s+\tfrac14=0,\qquad\text{hay}\qquad(2s-1)(s-1)=0$$

Vậy có hai chỗ gặp nhau, tại $s=\frac12$ và tại $s=1$. Oliver chỉ ngay vào chỗ thứ hai. "Một! Tớ đã bảo mà." Đúng là $1$ có thỏa phương trình. Nhưng với gia đình nào trên đời cũng vậy cả, vì $G(1)$ luôn bằng $1$. Riêng phương trình thì không cho biết ta đến chỗ nào trong hai chỗ. Cầu thang thì cho biết.

Cầu thang bắt đầu từ $0$, thấp hơn cả hai chỗ gặp. Đường cong thì không bao giờ đi xuống, như ta đã thấy ở truyện 9.1. Vậy nếu $q_r$ nhỏ hơn $\frac12$ thì $q_{r+1}=G(q_r)$ không vượt quá $G\left(\frac12\right)=\frac12$. Không bậc nào vượt qua được chỗ gặp đầu tiên. Các số ấy cũng không bao giờ giảm: gia đình nào đã tắt trong vòng $r$ trang thì cũng đã tắt trong vòng $r+1$ trang.

Những số chỉ có tăng mà không vượt quá $\frac12$ thì tiến dần về một độ cao $h$ nào đó. Độ cao nào? Lên đủ cao trên cầu thang thì $q_r$ và số kế tiếp $q_{r+1}$ đều gần bằng $h$. Đường cong liền một nét (liên tục), nên $G(q_r)$ gần bằng $G(h)$. Nhưng $G(q_r)$ chính là số kế tiếp, mà số ấy gần bằng $h$. Vậy $G(h)=h$, và $h$ là một chỗ gặp. Dưới $\frac12$ chẳng có chỗ gặp nào. Các số tiến dần về $\frac12$.

Xác suất để dòng họ bắt đầu từ một người nhà Quince có ngày tắt là $\frac12$.

Alice chưa tin ngay vào cầu thang. Cô nhờ máy tính của ông giữ kho bịa ra $10\,000$ gia đình theo đúng bảng của ta, mỗi gia đình nhiều nhất $100$ trang. Gia đình nào có một trang đủ $200$ tên thì cô coi là an toàn. Dòng họ đã tắt ở $5015$ gia đình. Theo xác suất $\frac12$ thì phải là $5000$, và một biến đếm như thế thường lệch chừng $50$. Như vậy chưa chứng minh được gì, nhưng nếu ta sai nhiều thì đã lộ ra.

Cỗ máy còn làm được một việc nữa. Nếu đưa cả một móc áo vào, ta được $G(G(s))$, và đó là móc áo cho số tên ở trang thứ hai sau Augustus. Khi có $k$ người con, số tên ấy là tổng của $k$ biến đếm độc lập, và theo truyện 9.2 tổng này có móc áo $G(s)^k$.

## Ba gia đình khác nhau

Có phải lúc nào cũng là một nửa? Không, con số ấy do bảng mà ra. Mà nhiều khi trước số $1$ chẳng có chỗ gặp nào cả. Đây là ba gia đình với ba bảng.

| Gia đình | Xác suất có 0, 1, 2 con | Kỳ vọng | Phương trình $G(s)=s$ | Dòng họ tắt |
|---|---|---:|---|---|
| Thưa dần | $\frac12$, $\frac14$, $\frac14$ | 0,75 | $(s-1)(s-2)=0$ | chắc chắn |
| Ngang bằng | $\frac12$, $0$, $\frac12$ | 1 | $(s-1)^2=0$ | chắc chắn |
| Quince | $\frac14$, $\frac14$, $\frac12$ | 1,25 | $(2s-1)(s-1)=0$ | với xác suất $\frac12$ |

Kỳ vọng quyết định tất cả, và nhìn vào đầu bên phải của đường cong thì hiểu vì sao. Đường cong nào cũng tới điểm $(1;1)$, và đường thẳng cũng tới đó. Đường thẳng có độ dốc $1$. Đường cong thì có độ dốc tại đó bằng kỳ vọng (truyện 9.1). Giả sử kỳ vọng lớn hơn $1$. Khi ấy ở đó đường cong dốc hơn đường thẳng. Từ điểm $(1;1)$ lùi lại một bước nhỏ: đường cong tụt xuống nhiều hơn đường thẳng, nên nằm dưới đường thẳng. Nhưng tại $s=0$, đường cong cao $\frac14$, còn đường thẳng cao $0$. Từ trên xuống dưới thì phải có chỗ cắt nhau, và đó là chỗ gặp đầu tiên.

Nếu kỳ vọng không quá $1$ và có thể có từ hai con trở lên thì đường cong càng đi càng dốc, tới cuối mới dốc nhất. Trước đó độ dốc nhỏ hơn $1$, nên cho đến $1$ đường cong luôn ở phía trên đường thẳng. Chỉ có một chỗ gặp, và cầu thang leo tới tận $1$. Nếu mỗi người có nhiều nhất một con thì đường cong là một đường thẳng, và cũng nằm phía trên, miễn là xác suất không có con lớn hơn $0$.

![Hình 4. Ba đường cong và đường thẳng. Chỉ đường cong cuối cùng đi từ dưới lên, và trước đó hai đường đã gặp nhau.](figs/04-vi.svg)

Gia đình ngang bằng làm ai cũng ngạc nhiên. Tính trung bình, một tên nối tiếp một tên, thế mà dòng họ vẫn chắc chắn tắt. Sau $100$ trang, cứ $100$ dòng họ như thế thì khoảng $98$ đã tắt. Vài dòng họ còn lại có những trang trung bình chừng $53$ cái tên, và chỉ riêng họ giữ cho kỳ vọng vẫn là $1$.

Có một ngoại lệ với kỳ vọng $1$: nếu ai cũng có đúng một con mang tiếp họ thì chẳng còn gì để may rủi. Khi ấy đường cong trùng với đường thẳng, và dòng họ không bao giờ tắt.

## Ba cái tên ở trang cuối

Đáp số $\frac12$ của ta là cho một người lúc bắt đầu. Nhưng Augustus đã là chuyện xưa. Trang cuối có chữ mang ba cái tên, Clement, Dora và Ellis, và mỗi người là một khởi đầu mới. Dòng họ chỉ tắt khi cả ba nhánh cùng tắt. Các nhánh độc lập với nhau, nên

$$\tfrac12\cdot\tfrac12\cdot\tfrac12=\tfrac18$$

![Hình 5. Xác suất để dòng họ có ngày tắt, khi trang cuối có một, hai, ba và bốn cái tên.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ một trang đến mọi trang.](figs/06-vi.svg)

Dưới câu hỏi của gia đình, ông giữ kho viết: "Xác suất để có ngày dòng họ dừng ở một trang là $\frac18$. Còn $\frac78$ là đóng bao nhiêu trang cũng không đủ. Xin cứ đóng tiếp." Oliver cởi dải ruy băng ra và kẹp vào giữa sách làm dấu trang.

Trong lúc chờ mực khô, mọi người đợi ai đó đến bấm chuông để mang sách về nhà. Sẽ phải đợi bao lâu? Một giờ, hay hai giờ rưỡi, hay hai giờ mười lăm phút? Một quãng thời gian chờ có thể dừng ở giữa hai chiếc mấu bất kỳ. Khi các giá trị không đi theo từng nấc, móc áo sẽ ra sao?

## Bí mật toán học

> **Mô hình:** lúc đầu có một thành viên. Mỗi thành viên có $k$ con với xác suất $p_k$, độc lập với mọi thành viên khác. Gọi $G$ là hàm sinh xác suất của bảng này, và $m$ là kỳ vọng của bảng.
>
> **Từng đời một:** xác suất $q_r$ để gia đình đã tắt trong vòng $r$ đời được cho bởi $q_1=G(0)$ và $q_{r+1}=G(q_r)$. Số người của đời $2$ có hàm sinh $G(G(s))$, của đời $3$ có $G(G(G(s)))$, cứ thế tiếp. Kỳ vọng của số người ở đời $r$ là $m^r$.
>
> **Tuyệt chủng:** xác suất $q$ để gia đình có ngày tắt là nghiệm **nhỏ nhất** của $G(s)=s$ trong đoạn từ $0$ đến $1$.
>
> **Kỳ vọng quyết định:** nếu $p_1<1$ thì $q=1$ khi $m\le1$, và $q<1$ khi $m>1$.
>
> **Nhiều thành viên hơn:** nếu lúc đầu có $n$ thành viên độc lập thì xác suất là $q^n$.

Cách đọc các ký hiệu: chữ $r$ nhỏ đếm số đời sau đời đầu tiên, còn $m^r$ là $r$ thừa số $m$ nhân với nhau. $G(G(s))$ nghĩa là "tính $G(s)$ trước, rồi đưa kết quả vào $G$". Quy tắc này cũng đúng cho mọi tổng có số số hạng ngẫu nhiên: nếu số số hạng có hàm sinh $G_N$, mỗi số hạng có hàm sinh $G$, và tất cả độc lập, thì tổng có hàm sinh $G_N(G(s))$. Quy tắc nghiệm nhỏ nhất đúng cho mọi bảng, kể cả khi có thể có hơn hai con, và lý do chính là cầu thang trong truyện.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Quá trình phân nhánh | Mỗi đời một trang | Mô tả dòng họ, tế bào hay tin nhắn được chuyển tiếp |
| Hỏi những đứa con | Bảng có mỗi số con một hàng | Từ xác suất trước tìm xác suất sau |
| Bước $q_{r+1}=G(q_r)$ | Cỗ máy thêm một trang | Tính mà không phải kể ra mọi gia đình |
| Nghiệm nhỏ nhất | Chỗ gặp đầu tiên trên cầu thang | Tìm xác suất dòng họ tắt |
| Kỳ vọng so với $1$ | Đường cong đến từ phía trên hay phía dưới | Biết việc tắt có chắc chắn không |
| $q^n$ | Ba cái tên ở trang cuối | Bắt đầu với nhiều thành viên |

## Thử nghĩ xem

1. Trong một giọt canh có một tế bào. Sau một giờ, một tế bào hoặc chết, hoặc thành hai, mỗi khả năng có xác suất $\frac12$. Rồi lại tiếp tục như thế. Về lâu dài chuyện gì xảy ra?
2. Trong một gia đình khác, số con có móc áo $\frac1{16}(1+3s)^2$. Hãy kiểm tra rằng $s=\frac19$ và $s=1$ là hai nghiệm của $G(s)=s$. Dòng họ này tắt với xác suất bao nhiêu?
3. Giả sử cả ba người ở trang cuối của nhà Quince đều có hai con mang tiếp họ. Khi ấy xác suất để dòng họ có ngày tắt là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Đây là bảng của gia đình ngang bằng, có kỳ vọng $1$. Vậy các tế bào chắc chắn chết hết, dù kỳ vọng của số tế bào vẫn là $1$. 2. $\frac1{16}\left(1+\frac39\right)^2=\frac1{16}\cdot\frac{16}9=\frac19$, và $\frac1{16}\cdot4^2=1$. Phương trình bậc hai có nhiều nhất hai nghiệm. Dòng họ tắt với xác suất $\frac19$, nghiệm nhỏ hơn. 3. Trang mới có sáu cái tên, nên xác suất là $\left(\frac12\right)^6=\frac1{64}$.
:::

## Ghi chú lịch sử

**Chỗ gặp thứ hai.** Francis Galton hỏi trên tờ "Educational Times" xem theo thời gian có bao nhiêu dòng họ sẽ mất. Ông nhận được đúng một lời giải, và lời giải ấy sai. Mục sư H. W. Watson bèn nhận bài toán, và trong những năm 1870 hai người cùng công bố kết quả. Watson đưa hàm sinh vào chính nó, hết đời này sang đời khác, như ta đã làm. Trong một ví dụ của ông, kỳ vọng là $1{,}25$, và sau mười đời ông in xác suất $0{,}533$. (Chúng tôi tính ra $0{,}534$.) Rồi ông lấy nghiệm $1$ và viết rằng mọi dòng họ đều đi tới chỗ mất. Dãy số của chính ông thì tiến về khoảng $0{,}553$, theo phép tính của chúng tôi cho ghi chú này. Đó là nghiệm nhỏ hơn trong phương trình của ông.

*Nguồn: H. W. Watson và F. Galton, "On the Probability of the Extinction of Families", Journal of the Anthropological Institute 4 (1875), trang 138 đến 144.*
