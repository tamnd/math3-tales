---
title: Gấp đôi cái này hay gấp đôi cái kia
form: 2
quote: "Tôi gửi một cái mũ với một cái ô. Họ trả tôi một chiếc áo khoác và bảo thế cũng bằng nhau."
by: "Một vị khách ở phòng gửi đồ"
---

Chín giờ, Oliver đến quầy và không nói cho ai biết mình mang gì. Chín rưỡi, Alice đến, vẻ mặt đầy bí mật. Ông giữ quầy tiếp từng người một, xé hai tấm phiếu trong tập giấy rồi đặt cạnh nhau trên mặt quầy. Hai tấm phiếu giống hệt nhau.

| Người đến | Túi trái | Túi phải | Số lượt giới thiệu |
|---|---|---|---:|
| Oliver | $2$ bu lông sắt, $4$ bu lông đồng | $3$ đai ốc tròn, $1$ đai ốc vuông | 24 |
| Alice | $1$ bu lông sắt, $2$ bu lông đồng | $6$ đai ốc tròn, $2$ đai ốc vuông | 24 |

Tấm phiếu, như ta đã biết từ truyện 11.1, là một cái bảng. Số ở hàng $i$, cột $j$ là số thứ $i$ của túi trái nhân với số thứ $j$ của túi phải.

$$\begin{gathered}(2;\ 4)\otimes(3;\ 1)=\begin{pmatrix}2\cdot3&2\cdot1\\4\cdot3&4\cdot1\end{pmatrix}=\begin{pmatrix}6&2\\12&4\end{pmatrix}\\[4pt](1;\ 2)\otimes(6;\ 2)=\begin{pmatrix}1\cdot6&1\cdot2\\2\cdot6&2\cdot2\end{pmatrix}=\begin{pmatrix}6&2\\12&4\end{pmatrix}\end{gathered}$$

![Hình 1. Hai cặp túi khác nhau, một tấm phiếu.](figs/01-vi.svg)

## Con số bước qua mặt quầy

Chuyện này không khó hiểu. Bu lông của Oliver gấp đôi bu lông của Alice, còn đai ốc của Alice gấp đôi đai ốc của Oliver. Trong mỗi ô của bảng, một số bên trái nhân với một số bên phải. Thừa số $2$ nằm bên trái hay bên phải thì tích trong ô ấy vẫn thế.

$$(2\mathbf v)\otimes\mathbf w=2\,(\mathbf v\otimes\mathbf w)=\mathbf v\otimes(2\mathbf w)$$

Vậy ở quầy này, một con số có thể bước từ túi trái sang túi phải, rồi bước về. Ở đây $\mathbf v=(1;\ 2)$ và $\mathbf w=(3;\ 1)$. Con số ấy không nhất thiết là $2$. Nếu cả hai túi cùng đổi dấu, tức là số $-1$ vừa bước qua, tấm phiếu vẫn y nguyên.

![Hình 2. Thừa số 2 bước qua mặt quầy. Ba cách viết cho cùng một bảng.](figs/02-vi.svg)

Người ta cũng có thể gộp hai túi làm một. Túi trái gộp từ hai túi nhỏ thì tấm phiếu là tổng của hai tấm phiếu, vì con bu lông nào cũng vẫn gặp đúng những đai ốc như trước. Toàn bộ nội quy của quầy chỉ có thế:

| Quy tắc | Ở phòng ghép nối |
|---|---|
| $(\mathbf v+\mathbf v')\otimes\mathbf w=\mathbf v\otimes\mathbf w+\mathbf v'\otimes\mathbf w$ | Hai túi trái, một túi phải |
| $\mathbf v\otimes(\mathbf w+\mathbf w')=\mathbf v\otimes\mathbf w+\mathbf v\otimes\mathbf w'$ | Một túi trái, hai túi phải |
| $(c\mathbf v)\otimes\mathbf w=c\,(\mathbf v\otimes\mathbf w)=\mathbf v\otimes(c\mathbf w)$ | Một con số bước qua mặt quầy |

Cho $c=0$, quy tắc thứ ba nói rằng túi rỗng thì được phiếu rỗng: $\mathbf 0\otimes\mathbf w$ là tấm bảng gồm toàn số $0$.

::: {.verse}
**Số Hai đổi chỗ**

| Số Hai ở túi bên này,
| Nhìn sang túi nọ ngày ngày ngóng trông.
| Nửa đêm bước nhẹ như không,
| Vơi đi nửa số bu lông bên này.
| Bên kia ốc gấp đôi ngay,
| Mà trên tấm phiếu có thay số nào!
:::

## Cho cháu xin lại một nửa

Buổi tối, Oliver và Alice cầm phiếu quay lại. Hai bạn quyết định chưa ghép bu lông nữa, và mỗi người xin lại nửa bên trái của mình.

Ông giữ quầy đeo kính vào, đọc tấm phiếu: $6$, $2$, $12$, $4$. Từ bốn số ấy, ông phải nói được trong khay trái đã có gì. Với Oliver, câu trả lời đúng là $(2;\ 4)$. Với Alice, đó lại là $(1;\ 2)$. Hai tấm phiếu là một, mà ông giữ quầy cả đời chưa trả lời sai câu nào, nên lần này ông không trả lời. Ông đi vào phòng trong, và từ đó vọng ra tiếng xê dịch mấy cái thùng.

Một tấm phiếu đại diện cho mọi cặp túi tạo ra nó. Câu hỏi đặt cho tấm phiếu chỉ hợp lệ khi mọi cặp túi ấy đều cho cùng một câu trả lời. Khi đó ta nói câu trả lời được **định nghĩa tốt**. Ta đã gặp chuyện này với các không gian thương ở Chương 2, nơi một lớp kề có nhiều đại diện. Dưới đây là bốn câu hỏi cho tấm phiếu, mỗi câu hỏi hai lần:

| Câu hỏi | Hỏi bằng cặp của Oliver | Hỏi bằng cặp của Alice |
|---|---|---|
| Bên trái có gì? | $(2;\ 4)$ | $(1;\ 2)$ |
| Trái cộng phải bằng bao nhiêu? | $(5;\ 5)$ | $(7;\ 4)$ |
| Hóa đơn hết bao nhiêu, với phí $1;\ 4;\ 2;\ 5$? | $6+8+24+20=58$ | $58$ |
| Đổi chỗ hai khay thì phiếu ra sao? | $\begin{pmatrix}6&12\\2&4\end{pmatrix}$ | $\begin{pmatrix}6&12\\2&4\end{pmatrix}$ |

Hai câu đầu đã hỏng. Hai câu sau thì qua được với hai cặp này, nhưng còn vô số cặp khác cũng cho tấm phiếu ấy, chẳng hạn $(\tfrac12;\ 1)$ với $(12;\ 4)$, hay $(20;\ 40)$ với $(\tfrac3{10};\ \tfrac1{10})$. Không ai thử hết được.

May là không cần thử. Nếu câu hỏi, khi đặt cho một cặp túi, là song tuyến tính, thì theo truyện 11.1 câu trả lời là một tờ biểu đặt lên tấm phiếu. Tờ biểu chỉ nhìn thấy tấm phiếu, nên không thể phân biệt Oliver với Alice. Hóa đơn là song tuyến tính, việc đổi chỗ hai khay cũng thế. Còn "bên trái có gì?" thì không, vì khi gấp đôi túi phải, câu trả lời chẳng hề gấp đôi. Cách thử chỉ có vậy: đặt câu hỏi cho một cặp, rồi xem câu trả lời có tuyến tính theo từng nửa hay không.

![Hình 3. Hai câu mà tấm phiếu trả lời được và một câu thì không.](figs/03-vi.svg)

## Cuốn sổ cái không có trang cuối

Từ đầu đến giờ, trong túi toàn là các bộ số. Nhưng túi cũng có thể đựng một đa thức, một cỗ máy hay một dãy số dài vô tận, và chưa ai nói lúc ấy phải nhân những số nào với nhau. Có thể chọn trước một cơ sở. Ông giữ quầy không thích cách đó: tấm phiếu không nên phụ thuộc vào lựa chọn của một người. Không có số nào để điền thì viết phiếu bằng cách nào?

Ông với tay ra sau, kéo ra một cuốn sổ cái dày đến mức phải dùng đòn bẩy mới mở được. Đó là công trình của người giữ quầy đầu tiên, sống từ thời chưa ai nghĩ ra giấy kẻ ô. Người ấy dành cho mỗi cặp túi có thể có một trang riêng. Trang của $\mathbf v$ với $\mathbf w$ ta viết là $[\mathbf v,\mathbf w]$. Một đơn hàng là tổng của hữu hạn trang, trước mỗi trang có một con số, chẳng hạn $3\,[\mathbf v,\mathbf w]-[\mathbf v',\mathbf w]$. Ở bước này chưa có gì bằng gì cả. Trang của Oliver và trang của Alice là hai trang khác nhau, và ngay cả $[2\mathbf v,\mathbf w]$ với $2\,[\mathbf v,\mathbf w]$ cũng chẳng liên quan tới nhau.

Sau đó người giữ quầy đầu tiên viết các mẩu giấy xóa nợ. Mỗi mẩu là một đơn hàng được coi như không có gì:

$$\begin{gathered}[\mathbf v+\mathbf v',\mathbf w]-[\mathbf v,\mathbf w]-[\mathbf v',\mathbf w]\\ [\mathbf v,\mathbf w+\mathbf w']-[\mathbf v,\mathbf w]-[\mathbf v,\mathbf w']\\ [c\mathbf v,\mathbf w]-c\,[\mathbf v,\mathbf w]\\ [\mathbf v,c\mathbf w]-c\,[\mathbf v,\mathbf w]\end{gathered}$$

Đó chính là nội quy của quầy, viết lại từng điều một. Hai đơn hàng là cùng một tấm phiếu nếu hiệu của chúng ghép được từ các mẩu giấy ấy. Nói theo Chương 2, đây là một không gian thương: lấy không gian của mọi đơn hàng, rồi quy ước không nhìn thấy không gian con sinh bởi các mẩu giấy xóa nợ. Bây giờ hãy theo dõi trang của Oliver, với $\mathbf v=(1;\ 2)$ và $\mathbf w=(3;\ 1)$. Mẩu giấy loại ba biến $[2\mathbf v,\mathbf w]$ thành $2\,[\mathbf v,\mathbf w]$, mẩu giấy loại bốn lại biến thành $[\mathbf v,2\mathbf w]$, và đó là trang của Alice.

![Hình 4. Từ cuốn sổ cái đến những tấm phiếu. Các trang chỉ khác nhau vài mẩu giấy xóa nợ thì được dán thành một tấm phiếu.](figs/04-vi.svg)

Không gian mới gọi là **tích tensor** của $V$ và $W$, viết là $V\otimes W$, còn $\mathbf v\otimes\mathbf w$ là tấm phiếu của trang $[\mathbf v,\mathbf w]$. Mỗi phần tử của không gian này là một **tensor**. Tấm phiếu đến từ một cặp túi là một **tensor thuần**. Đơn hàng nào cũng là tổng của hữu hạn trang có con số đứng trước, mà con số thì lúc nào cũng chui được vào một trong hai túi. Vì thế mỗi tensor là tổng của hữu hạn tensor thuần. Bản thân tổng ấy có thể không thuần, như tấm bảng $1;\ 0$ trên $0;\ 1$ ở truyện 11.1.

Với hai túi, mỗi túi có hai số thực, cuốn sổ cái có một trang cho mỗi cặp điểm của mặt phẳng, và không ai viết nổi. Nhưng ta có thể xem trọn công việc ấy trên chiếc đồng hồ hai giờ, nơi chỉ có hai số $0$ và $1$, và $1+1=0$. Có $4$ kiểu túi trái và $4$ kiểu túi phải, thành $16$ trang và $2^{16}=65536$ đơn hàng. Một chương trình nhỏ đã đếm các mẩu giấy xóa nợ: chúng sinh ra một không gian con có số chiều $12$, phần còn lại có số chiều $16-12=4$. Như vậy có $2^4=16$ tấm phiếu, đúng bằng số bảng bốn ô mà mỗi ô ghi $0$ hoặc $1$.

## Lời hứa trên tường

Cuốn sổ cái chỉ cần mở một lần, để biết chắc rằng túi đựng gì thì cũng có phiếu. Sau đó ông giữ quầy chỉ dùng một câu, lồng khung treo trên tường:

*Mỗi quy tắc tuyến tính theo từng nửa của một cặp là đúng một quy tắc tuyến tính trên các tấm phiếu.*

Câu ấy gọi là **tính chất phổ dụng**. Cái tên nghe to tát, nhưng thứ mà câu ấy nói tới thì bạn đã cầm trong tay từ truyện 11.1. Hóa đơn là một quy tắc song tuyến tính trên các cặp túi, rồi thành một quy tắc tuyến tính trên các tấm bảng: "nhân với phí rồi cộng". Câu trên tường nói rằng lần nào cũng làm được như thế. Vì sao? Mỗi mẩu giấy xóa nợ chỉ nói rằng mọi thứ tuyến tính theo từng nửa, nên quy tắc song tuyến tính cho kết quả $0$ trên mỗi mẩu giấy. Quy tắc không nhìn thấy các mẩu giấy ấy, vậy đó là quy tắc trên các tấm phiếu. Và chỉ có một quy tắc tuyến tính như thế, vì ta đã biết kết quả trên mọi tensor thuần, mà tensor nào cũng là tổng của các tensor thuần.

![Hình 5. Tính chất phổ dụng. Đi thẳng hay đi vòng qua tấm phiếu đều tới cùng một kết quả.](figs/05-vi.svg)

Văn phòng tầng trên chưa hề thấy giấy kẻ ô. Ở đó người ta ghi mỗi tấm phiếu thành một cột bốn số, từ trên xuống là $6$, $2$, $12$, $4$. Vậy trên ấy có một tích tensor khác chăng? Phiếu trông có khác, nhưng văn phòng giữ cùng một lời hứa. Lời hứa của quầy biến việc "lập cột số cho cặp túi này" thành một ánh xạ tuyến tính đi lên cầu thang, và lời hứa của văn phòng cho một ánh xạ tuyến tính đi xuống. Tensor thuần nào đi lên rồi đi xuống cũng trở về y như cũ. Các tensor thuần sinh ra tất cả, nên tấm phiếu nào cũng trở về nguyên vẹn. Hai ánh xạ là ngược của nhau, và vì tấm phiếu của mỗi cặp túi phải khớp với cột số của chính cặp túi ấy, không còn cách nào khác để khớp hai nơi với nhau.

Bởi vậy có thể gọi tích tensor mà không cần hỏi "cái nào?". Cuốn sổ cái, tờ giấy kẻ ô và cột số tầng trên là ba cách ghi cùng một thứ.

![Hình 6. Hai văn phòng, một lời hứa. Chỉ có đúng một cách dịch đưa phiếu của mỗi cặp túi tới phiếu của chính cặp túi ấy.](figs/06-vi.svg)

## Khay trái chỉ có một con số

Oliver muốn biết cặp nhỏ nhất có thể là gì. Bu lông đã hết, cậu bèn đặt mỗi con số $3$ lên khay trái, còn khay phải là bộ số $(1;\ 2)$. Tấm phiếu chỉ có một hàng:

$$3\otimes(1;\ 2)=1\otimes(3;\ 6)$$

Số $3$ lập tức bước sang bên kia, để lại số $1$ trông chỗ. Khay trái chỉ có một con số thì lúc nào cũng làm được như vậy. Thế nên một con số ghép với một mũi tên lại cho ra một mũi tên. Viết bằng ký hiệu, $F\otimes V$ cũng chính là $V$, và $c\otimes\mathbf v$ ứng với $c\,\mathbf v$.

## Con đường đã đi

![Hình 7. Con đường của truyện này.](figs/07-vi.svg)

Tối hôm ấy, lúc quét nhà, họ nhặt được một tấm phiếu vô chủ. Hàng trên ghi $2$ và $4$, hàng dưới ghi $3$ và $6$. Ông giữ quầy lật mặt sau, cũng chẳng thấy tên ai. Liệu có cách nào biết tấm bảng này do những chiếc túi nào làm ra, hay chẳng có chiếc túi nào cả?

## Bí mật toán học

> Cho $V$ và $W$ là hai không gian vector trên trường $F$, hữu hạn chiều hay không đều được.
>
> **Tích tensor** của $V$ và $W$ là một không gian vector $V\otimes W$ cùng với một ánh xạ song tuyến tính $(\mathbf v,\mathbf w)\mapsto\mathbf v\otimes\mathbf w$ có tính chất sau.
>
> **Tính chất phổ dụng:** với mỗi không gian vector $U$ và mỗi ánh xạ song tuyến tính $\beta$ từ các cặp vào $U$, có đúng một ánh xạ tuyến tính $\tilde\beta:V\otimes W\to U$ sao cho
>
> $$\tilde\beta(\mathbf v\otimes\mathbf w)=\beta(\mathbf v,\mathbf w)\quad\text{với mọi }\mathbf v,\mathbf w.$$
>
> **Tồn tại:** lấy không gian có một vector cơ sở cho mỗi cặp, rồi lập không gian thương theo bốn loại mẩu giấy xóa nợ.
>
> **Duy nhất:** giữa hai tích tensor của $V$ và $W$ có đúng một ánh xạ tuyến tính đưa mỗi $\mathbf v\otimes\mathbf w$ tới $\mathbf v\otimes\mathbf w$ của bên kia, và đó là một đẳng cấu.
>
> Tensor có dạng $\mathbf v\otimes\mathbf w$ gọi là **thuần**. Mỗi tensor là tổng của hữu hạn tensor thuần.

Cách đọc các ký hiệu: $\otimes$ đứng giữa hai vector thì chỉ một tấm phiếu, đứng giữa hai không gian thì chỉ không gian của mọi tấm bảng. Chữ $\tilde\beta$ là quy tắc tuyến tính trên các tấm phiếu, ứng với quy tắc $\beta$ trên các cặp. Muốn định nghĩa một ánh xạ tuyến tính trên $V\otimes W$, ta viết một quy tắc cho các cặp, kiểm tra rằng quy tắc ấy song tuyến tính, rồi tính chất phổ dụng cho ta ánh xạ cần tìm.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Con số bước qua quầy | Số Hai nửa đêm đổi chỗ | Thấy hai cặp túi có thể chung một tấm phiếu |
| Định nghĩa tốt | "Cho cháu xin lại một nửa" | Thử câu hỏi trước khi trả lời |
| Bốn loại giấy xóa nợ | Cuốn sổ cái dày cộp | Lập phiếu cho túi đựng bất cứ thứ gì |
| Tensor thuần | Tấm phiếu từ một cặp túi | Cộng lại thì được mọi tensor |
| Tính chất phổ dụng | Câu chữ trong khung | Biến quy tắc song tuyến tính thành ánh xạ tuyến tính |
| Duy nhất | Quầy và văn phòng chỉ khớp theo một cách | Yên tâm đổi cách ghi |

## Thử nghĩ xem

1. Tìm một cặp có túi trái là $(5;\ 10)$ và tấm phiếu là $\begin{pmatrix}6&2\\12&4\end{pmatrix}$.
2. Viết $(2;\ 1)\otimes(1;\ -1)$ thành bảng. Rồi viết một cặp thứ hai có cùng bảng ấy.
3. Một quy tắc đưa cặp $\mathbf v$, $\mathbf w$ tới số đầu tiên của $\mathbf v$ nhân với vector $\mathbf w$. Tấm phiếu có trả lời được câu hỏi này không?

::: {.answers}
**Lời giải.** 1. Thừa số $5$ đã bước vào túi trái của Alice, nên túi phải là $(6;\ 2)$ chia cho $5$, tức là $(\tfrac65;\ \tfrac25)$. 2. Bảng là $\begin{pmatrix}2&-2\\1&-1\end{pmatrix}$. Một cặp khác là $(-2;\ -1)$ với $(-1;\ 1)$, và còn nhiều cặp nữa. 3. Có. Quy tắc này tuyến tính theo $\mathbf v$ với mỗi $\mathbf w$ cố định, và tuyến tính theo $\mathbf w$ với mỗi $\mathbf v$ cố định. Câu trả lời là hàng thứ nhất của bảng.
:::

## Ghi chú lịch sử

**Điều không đọc lại được.** Năm 1901, E. B. Wilson xuất bản một cuốn sách về vector, soạn theo bài giảng của thầy mình là J. Willard Gibbs. Trong sách, hai vector viết cạnh nhau tạo thành một tích, và sách nói thẳng tích ấy đánh mất điều gì: có thể chuyển một thừa số vô hướng bất kỳ từ vector này sang vector kia. Ngoài chuyện đó ra, sách viết tiếp, biết tích là biết hai vector. Câu chuyện của Oliver và Alice gói gọn trong hai câu ấy. (Nếu tích bằng 0 thì ít nhất một trong hai vector là vector 0, và không tìm lại được vector còn lại.)

*Nguồn: E. B. Wilson, Vector Analysis, founded upon the lectures of J. Willard Gibbs, New York 1901, mục 102.*

**Một từ đổi nghề.** Từ "tensor" bắt nguồn từ một động từ Latinh nghĩa là "kéo căng". Năm 1846, W. R. Hamilton dùng từ này để chỉ độ lớn của một quaternion, tức là một loại số có bốn phần. Nghĩa ấy nay không ai dùng nữa. Năm 1898, nhà vật lý Woldemar Voigt ở Göttingen dùng từ "tensor" cho những đại lượng mô tả tinh thể, rồi Einstein và Grossmann tiếp nhận từ này vào năm 1913. Vậy từ này có trước không gian của những tấm phiếu, và lúc đầu chẳng dính dáng gì tới các cặp.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (T)", MacTutor, Đại học St Andrews.*
