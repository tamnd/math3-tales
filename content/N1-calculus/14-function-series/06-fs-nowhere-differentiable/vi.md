---
title: Ngọn đồi không chỗ nào trơn
form: 2
quote: "Chúng tôi đặt một ngọn đồi. Hàng gửi đến là một cái cưa, mà cái cưa này còn đẻ con."
by: "Viện bảo tàng, trong lá thư thứ ba"
---

Cậu Oliver kẹp một cây thước gỗ dưới nách, bước vào xưởng. Ngọn đồi thứ hai của viện bảo tàng đã lớn lên được mười tối, và cậu muốn làm điều người ta vẫn làm với mọi ngọn đồi: kê thước vào sườn rồi đọc độ dốc.

Ngọn đồi dài một mét. Bác Vessolm cắt từng lớp bằng cưa. Lớp thứ nhất là một chiếc răng duy nhất, cao nửa mét ở giữa ván. Lớp thứ hai có hai răng, cao một phần tư mét, lớp thứ ba bốn răng, cao một phần tám. Lớp sau thấp bằng nửa lớp trước và mịn gấp đôi, còn các cạnh thì cùng một độ nghiêng: đi ngang một mét thì lên một mét, hoặc xuống một mét. Đơn đặt hàng ghi rằng không có lớp cuối cùng.

![Hình 1. Ba lớp đầu tiên. Răng nhỏ dần, nhưng các cạnh vẫn dốc như nhau.](figs/01-vi.svg)

| Sau tối thứ | Độ cao tại $\frac12$ (m) | tại $\frac14$ | tại $\frac18$ | tại $\frac13$ |
|---:|---:|---:|---:|---:|
| 1 | 0,5 | 0,25 | 0,125 | 0,333 |
| 2 | 0,5 | 0,5 | 0,25 | 0,5 |
| 3 | 0,5 | 0,5 | 0,375 | 0,583 |
| 10 | 0,5 | 0,5 | 0,375 | 0,666 |

Bản vẽ của ngọn đồi không có bước nhảy. Các độ dày lớn nhất là $\frac12+\frac14+\frac18+\cdots$, tổng bằng 1, mà ngân sách có tổng là đủ rồi (Truyện 14.5). Sau tối thứ $n$, tất cả các lớp sắp tới gộp lại dày nhiều nhất $\frac1{2^n}$ mét. Sau mười tối, con số ấy chưa đến một milimét.

![Hình 2. Ngọn đồi sau 1, 2, 3 tối và bản vẽ.](figs/02-vi.svg)

## Giữa hai cái góc

"Đồi này có góc," Oliver nói, "nhưng giữa hai góc bao giờ cũng có một đoạn thẳng. Mình chỉ cần tránh các góc ra." Cậu đặt thước vào chỗ 0,3. Trên ngọn đồi của tối thứ 3, thước nằm khít. Sang tối thứ 4 thì không: một cái góc mới đã đội lên ngay dưới cây thước.

Cậu mong thế cũng chẳng phải nhiều. Một đường cong không có bước nhảy có thể có góc ở chỗ này chỗ kia, có khi cả trăm góc. Nhưng thế nào cũng phải có một chỗ mà nó có độ dốc, nghĩa là nhìn qua một chiếc kính đủ mạnh thì thấy thẳng (Chương 7). Đã có thời nhiều nhà toán học cũng tin như vậy.

Cô bé Alice thử dùng kính. Cô soi khúc bản vẽ từ $\frac14$ đến $\frac12$, và nhận ra ngay hình quen. Vẫn là cả ngọn đồi, hẹp còn một phần tư, thấp còn một phần tư, đặt trên một bậc cao nửa mét. Ngọn đồi con này lại có một khúc của riêng mình, trên đó là một ngọn đồi còn nhỏ hơn nữa.

![Hình 3. Bên trái là bản vẽ, bên phải là khúc trong khung, phóng to bốn lần. Lại đúng bản vẽ ấy.](figs/03-vi.svg)

Hình này gợi ý rất rõ, nhưng chưa phải là lý do. Không phải khúc nào cũng giống thế, mà số chỗ thì vô hạn. Ta cần một thứ đếm được.

## Cộng một hay trừ một

Sau tối thứ $n$, ngọn đồi là một đường gấp khúc. Tấm ván chia thành $2^n$ khúc bằng nhau, trên mỗi khúc có đúng một đoạn thẳng. Mọi lớp về sau đều có độ cao 0 tại hai đầu của mỗi khúc. Vậy hai đầu của một đoạn thẳng không bao giờ dịch chuyển nữa: chúng đã thuộc về bản vẽ.

Bây giờ bạn hãy chọn một chỗ $x$ bất kỳ rồi đứng yên ở đó. Tối nào phía trên bạn cũng có một đoạn thẳng. (Nếu $x$ đúng là một cái góc thì lấy đoạn bên phải, còn ở mép phải tấm ván thì lấy đoạn bên trái.) Đoạn ấy dốc bao nhiêu? Mỗi lớp góp vào đó một cạnh răng, cạnh này đi lên với độ dốc $1$ hoặc đi xuống với độ dốc $-1$. Vậy độ dốc của đoạn thẳng là tổng của $n$ số, số nào cũng là $+1$ hoặc $-1$.

| Tối thứ | Độ dốc trên $x=0{,}3$ | trên $x=\frac13$ | trên $x=0$ |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 0 | 0 | 2 |
| 3 | 1 | 1 | 3 |
| 4 | 2 | 0 | 4 |
| 5 | 1 | 1 | 5 |
| 6 | 0 | 0 | 6 |

Bạn hãy đọc dọc một cột bất kỳ. Từ tối này sang tối sau, con số thay đổi đúng 1, lên hoặc xuống. Nó có thể đi qua đi lại như ở chỗ 0,3, hoặc leo mãi như ở chỗ 0. Chỉ có điều nó chẳng bao giờ dừng. Các số muốn tiến về một giới hạn thì phải xích lại gần nhau (Chương 3), còn ở đây hai số liền nhau luôn cách nhau đúng 1.

![Hình 4. Độ dốc của đoạn thẳng trên ba chỗ, qua từng tối. Bước nào cũng là lên một hoặc xuống một.](figs/04-vi.svg)

::: {.verse}
**Cây thước không yên**

| Kê thước lên sườn đồi,
| Vừa khít một ngày thôi.
| Tối về đồi mọc góc,
| Thước lại kênh lên rồi.
|
| Lên một rồi xuống một,
| Độ dốc đổi liên miên.
| Đêm nào cũng một bước,
| Không đêm nào đứng yên.
:::

## Vì sao bản vẽ không có độ dốc ở đó

Những độ dốc ấy là của các đoạn thẳng trên những ngọn đồi dở dang. Chúng nói gì về bản vẽ? Hai đầu của mỗi đoạn đều nằm trên bản vẽ, một đầu bên trái $x$, một đầu bên phải, hoặc ở ngay tại $x$. Gọi hai đầu là $A$ và $B$, gọi $P$ là điểm của bản vẽ ở ngay chỗ $x$. Từ $A$ có thể đi thẳng tới $B$. Cũng có thể đi từ $A$ tới $P$ rồi từ $P$ tới $B$. Đường thẳng không thể dốc hơn cả hai chặng của đường vòng, cũng không thể thoải hơn cả hai. Độ dốc của đường thẳng nằm giữa độ dốc của hai chặng. Trong hình, chặng đầu có độ dốc 2,7, chặng sau $-0{,}1$, còn đường thẳng có độ dốc 1. (Nếu $P$ trùng với $A$ hoặc $B$ thì một chặng chính là cả đường.)

![Hình 5. Đường thẳng từ A tới B và đường vòng qua P. Đường thẳng màu xanh, đường vòng màu cam, và mọi thứ đều vẽ thoải hơn thật.](figs/05-vi.svg)

Giả sử bản vẽ có độ dốc tại $x$, chẳng hạn 0,4. Có độ dốc tại $x$ nghĩa là: những đường nối $P$ với các điểm của bản vẽ ở gần $P$ có độ dốc gần 0,4 bao nhiêu tùy ý (Chương 7). Mỗi tối khúc ván lại hẹp đi một nửa, nên $A$ và $B$ tiến về $P$. Vậy độ dốc của cả hai chặng đều tiến về 0,4, và độ dốc nằm giữa cũng buộc phải tiến về 0,4. Nhưng độ dốc nằm giữa chính là các số trong bảng, mà các số ấy không bao giờ dừng lại. Vậy tại $x$ không có độ dốc 0,4, và thay 0,4 bằng số nào khác cũng thế.

Lý lẽ này chẳng dựa vào điều gì riêng của $x$. Vậy bản vẽ không có độ dốc ở bất cứ chỗ nào. Đó là một đường cong liên tục mà **không khả vi tại điểm nào**, và nó mang tên **hàm Takagi**, theo tên người đã nghĩ ra nó.

Còn một điều nên nói, vì từ truyện trước rất dễ kết luận quá tay. Độ dốc của các lớp là $\pm1$, và ngân sách $1+1+1+\cdots$ không có tổng. Riêng điều đó chưa chứng minh được gì (Truyện 14.5). Phải nhờ bảng số ta mới dám nói "không": tối nào độ dốc cũng đổi đúng 1.

## Dựng núi bằng cách chia đôi

Muốn dựng ngọn đồi này, bạn không cần cưa, chỉ cần bút chì và thước. Vẽ một đoạn thẳng từ mép trái tấm ván sang mép phải. Lấy điểm giữa, nâng lên một nửa bề ngang. Giờ có hai đoạn. Lấy điểm giữa của mỗi đoạn, nâng lên một nửa bề ngang của *chính đoạn ấy*. Giờ có bốn đoạn. Sau mười lượt, bạn có ngọn đồi của tối thứ 10, phần còn thiếu thì nét bút chì đã che hết.

Máy tính vẽ núi cho phim và trò chơi cũng theo cách này, chỉ khác là ở mỗi điểm giữa, một con số ngẫu nhiên quyết định nâng lên hay hạ xuống bao nhiêu. Người viết các chương trình ấy bảo vậy, ta tạm tin. Độ dốc trên một ngọn núi như vậy tùy thuộc vào độ dài cây thước, y như ở đây. Vì thế ai đo một sườn gồ ghề thì nên ghi luôn thước của mình dài bao nhiêu.

![Hình 6. Ba lượt chia đôi. Điểm giữa của mỗi đoạn được nâng lên một nửa bề ngang của đoạn ấy.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Hai phép đếm trên cùng các lớp. Độ cao thì có tổng, độ dốc thì không bao giờ dừng.](figs/07-vi.svg)

Viện bảo tàng trả tiền, rồi nhờ thêm một việc. Họ muốn gửi các bản sao của ngọn đồi đến trường học, cắt bằng máy, mà máy chỉ hiểu đa thức: những đường cong trơn, mỗi đường một công thức dài hữu hạn. "Chỗ nào cũng lệch không quá một milimét," thư viết. Một đường trơn mà bám sát được ngọn đồi không trơn ở đâu cả ư?

## Bí mật toán học

> **Hàm Takagi.** Gọi $s(x)$ là khoảng cách từ $x$ đến số nguyên gần nhất. Đặt $T(x)=\sum_{k=0}^\infty\frac{s(2^kx)}{2^k}$.
>
> **Định lý.** $T$ liên tục trên $\mathbb R$ và không có đạo hàm tại điểm nào.
>
> **Liên tục.** $0\le\frac{s(2^kx)}{2^k}\le\frac1{2^{k+1}}$ và $\sum\frac1{2^{k+1}}=1$. Tiêu chuẩn M cho ta hội tụ đều.
>
> **Không có đạo hàm.** Với $x$ và $n\ge1$ cho trước, chọn số nguyên $j$ sao cho $a_n=\frac j{2^n}\le x<\frac{j+1}{2^n}=b_n$. Khi đó
> $$D_n=\frac{T(b_n)-T(a_n)}{b_n-a_n}=\sum_{k=0}^{n-1}(\pm1),\qquad |D_{n+1}-D_n|=1.$$
> Nếu $T'(x)$ tồn tại thì $D_n\to T'(x)$. Nhưng $(D_n)$ không phải là dãy Cauchy.

Hàm số $s$ là một đường răng cưa chạy suốt cả đường thẳng: bằng 0 tại các số nguyên và bằng $\frac12$ ở chính giữa hai số nguyên liền nhau. Số hạng thứ $k$ là lớp của tối thứ $k+1$, và $\frac12$ là độ cao của chiếc răng đầu tiên. $D_n$ là hệ số góc, hay độ dốc, của đoạn thẳng ở chỗ $x$ sau tối thứ $n$. Với các số hạng có $k\ge n$, các số $2^ka_n$ và $2^kb_n$ là số nguyên, nên những lớp ấy không góp gì vào $D_n$. Đoạn tiếp theo là một nửa của đoạn trước: trên đó các dấu cũ giữ nguyên, và thêm một dấu mới. Vì thế $D_{n+1}-D_n$ bằng $1$ hoặc $-1$. Bước "$D_n\to T'(x)$" chính là đường vòng qua $P$, và bước này cần $a_n\le x\le b_n$.

## Sổ tay của Alice

| Ý | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Liên tục mà không khả vi ở đâu | Ngọn đồi răng cưa | Trả lời câu "thế nào chẳng có chỗ trơn" |
| Hai đầu không dịch chuyển nữa | Hai đầu của một đoạn thẳng | Đo bản vẽ ngay trên ngọn đồi dở dang |
| Mỗi tối $+1$ hoặc $-1$ | Người đi bộ, tối nào cũng bước một bước | Thấy độ dốc không thể dừng lại |
| Đường vòng qua $P$ | Đường thẳng và hai chặng | Từ đoạn thẳng vắt qua $x$ suy ra độ dốc tại $x$ |
| Bản sao nhỏ bên trong | Khúc từ $\frac14$ đến $\frac12$ | Hiểu vì sao kính nào cũng không làm cho thẳng |

## Thử nghĩ xem

1. Bản vẽ cao bao nhiêu tại chỗ $\frac38$? Những tối nào góp vào chỗ ấy?
2. Hãy viết độ dốc của đoạn thẳng ở chỗ $x=\frac12$ trong các tối từ 1 đến 5. Các số ấy nói gì về phía bên phải của chỗ này?
3. Bác Vessolm làm răng của lớp $k$ chỉ cao $\frac1{4^k}$ mét, với $k=1,2,3,\ldots$, vẫn $2^{k-1}$ răng trên ván. Cạnh răng của lớp $k$ dốc bao nhiêu? Độ dốc có còn đi qua đi lại mãi được không?

::: {.answers}
**Lời giải.** 1. Các lớp góp $\frac38$, rồi $\frac12\cdot\frac14=\frac18$, rồi $\frac14\cdot\frac12=\frac18$, sau đó là 0. Độ cao là $\frac58$ mét, đạt được từ tối thứ 3. 2. Đó là $-1;0;1;2;3$. Về sau mỗi tối tăng thêm 1, nên ở phía bên phải ngọn đồi dốc hơn mọi đường thẳng: $\frac12$ là đáy của một rãnh nhọn. 3. Nửa chiếc răng của lớp $k$ rộng $\frac1{2^k}$ mét và cao $\frac1{4^k}$ mét, nên cạnh răng có độ dốc $\frac1{2^k}$. Các số này có tổng bằng 1, nên bây giờ độ dốc ở mỗi chỗ đều tiến về một số. Cả các góc cũng mất. Tại $\frac12$, độ dốc phía bên phải tiến về $-\frac12+\frac14+\frac18+\cdots=0$, và phía bên trái cũng tiến về 0. Ngọn đồi hoàn thành chính là đường cong trơn $x(1-x)$.
:::

## Ghi chú lịch sử

**Đường cong được tìm ra nhiều lần.** Năm 1872, Weierstrass trình Viện Hàn lâm Berlin một bài viết về một hàm số liên tục không có độ dốc ở đâu, ghép từ các sóng cosin. Paul du Bois-Reymond cho in hàm số ấy năm 1875. Ngọn đồi răng cưa thì ra đời năm 1903, trong bài báo của Teiji Takagi có tên "Một ví dụ đơn giản về hàm số liên tục không có đạo hàm". Về sau nhiều người tìm lại được gần đúng đường cong này mà không biết đến ông, chẳng hạn Bartel van der Waerden năm 1930, dùng phần mười thay cho phần hai.

**Một thứ tai ương.** Không phải ai cũng vui với những đường cong như thế. Năm 1893, Charles Hermite viết cho Thomas Stieltjes rằng ông hoảng sợ quay mặt đi trước "tai ương đáng buồn" là các hàm số không có đạo hàm. Năm 1899, Henri Poincaré than phiền về vô số hàm số kỳ quặc, đặt ra dường như chỉ để thật khác những hàm số tử tế và có ích. Việc nghiên cứu vẫn cứ tiếp tục. Năm 1933, một tạp chí hỏi bạn đọc: ngọn đồi của Takagi dốc vô hạn ở những chỗ nào? Năm 1936 có người trả lời, nhưng lời giải ấy có một chỗ sai mà rất lâu không ai để ý. Phải 77 năm câu hỏi mới được trả lời đúng.

*Nguồn: P. C. Allaart và K. Kawamura, "The Takagi function: a survey" (2011); A. Pinkus, "Weierstrass and approximation theory" (2000); "The function concept", MacTutor History of Mathematics Archive.*
