---
title: Hai thanh gần như là một
form: 2
quote: "Tôi nhẹ như không. Cứ hỏi ai cũng biết."
by: "Một con bướm đêm, đang đậu trên kim đồng hồ"
---

Sổ trực đêm của Xưởng Tối có một cột dành cho ghi chú. Cột ấy để trống lâu đến nỗi người ta đem ra ghi những thứ cần mua ngoài chợ. Hôm nay cô bé Alice, gặp gì cũng hỏi tại sao, và Oliver, việc gì cũng muốn mình là người đầu tiên, được phép xem cuốn sổ dưới ánh sáng ban ngày. Dưới lòng Thung lũng Cỗ Máy thì ánh sáng ban ngày nghĩa là cái đèn tốt nhất.

Có cuốn sổ là vì hai cái tay quay. Ban đêm, người gác xưởng quay mỗi tay một số vòng, và sáng ra phải có người biết mỗi tay đã quay bao nhiêu vòng. Nhưng chuyện đó thì không ai nhìn thấy được. Người ta chỉ thấy hai mặt số. Đốc công Dunmirra nghe tiếng máy là biết hết, bà chẳng cần đến sổ. Bà đưa sổ cho giáo sư Abel, giáo sư đưa cho Oliver, vì Oliver đã chìa tay ra sẵn.

## Hai mặt số và hai tay quay

Mỗi mặt số treo ở đầu một thanh sắt, và thanh nào cũng nối với cả hai tay quay. Nếu tay quay thứ nhất đi $x$ vòng, tay quay thứ hai đi $y$ vòng, thì hai mặt số chỉ:

$$\begin{gathered}\text{mặt số thứ nhất}=x+y\\ \text{mặt số thứ hai}=x+1{,}01\,y\end{gathered}\qquad A=\begin{pmatrix}1&1\\1&1{,}01\end{pmatrix}$$

![Hình 1. Hai tay quay, hai thanh, hai mặt số. Hai thanh làm việc gần như giống hệt nhau.](figs/01-vi.svg)

Trong sổ ghi $2$ và $2$. Oliver làm phép trừ. Hai mặt số bằng nhau, vậy $0{,}01\,y=0$, suy ra $y=0$. Tay quay thứ nhất được hai vòng, tay quay thứ hai không vòng nào. Cho chắc, cậu thay vào thử lại: $2+0=2$, rồi $2+0=2$. Khớp hoàn toàn.

Đúng lúc ấy người gác xưởng bước vào, bảo rằng ông quay mỗi tay một vòng, đêm nào trong đời ông cũng thế. Nếu vậy thì hai mặt số phải chỉ $2$ và $2{,}01$. Mọi người soi đèn vào mặt số thứ hai. Trên cây kim có một con bướm đêm đang ngủ, và nó đè cây kim xuống đúng một phần trăm.

## Con bướm nặng một vòng

Đọc sai $0{,}01$ thì nghe chẳng có gì to tát. Ta nghĩ kết quả chắc cũng chỉ sai cỡ ấy, chẳng hạn $1{,}01$ thay vì $1$. Oliver cũng nghĩ vậy. Thế nhưng kết quả đúng là $(1;1)$, còn cậu tìm ra $(2;0)$. Alice lập một bảng, xem với những số đọc khác thì người ta sẽ kết luận ra sao.

| Mặt số thứ nhất | Mặt số thứ hai | Số vòng $x$ | Số vòng $y$ |
|---:|---:|---:|---:|
| 2 | 2 | 2 | 0 |
| 2 | 2,005 | 1,5 | 0,5 |
| 2 | 2,01 | 1 | 1 |
| 2 | 2,02 | 0 | 2 |

Dòng nào cũng tính đúng cả. Nguyên do nằm ở hai thanh sắt. Hai thanh làm việc gần như nhau, nên chỉ còn chênh lệch nhỏ xíu giữa hai mặt số là phân biệt được hai tay quay. Chênh lệch ấy là $0{,}01\,y$, và muốn tìm $y$ thì phải nhân nó với $100$. Phần sai nằm trong chênh lệch cũng bị nhân theo. Người gác xưởng ghi vào cột ghi chú còn trống: "Một con bướm. Cân nặng: một vòng."

Hãy so với cỗ máy ở phòng bên, có mặt số thứ hai chỉ $x-y$. Ở đó, với số vòng $(1;1)$, hai mặt số chỉ $2$ và $0$. Nếu cũng con bướm ấy làm số $0$ thành $-0{,}01$ thì ta tìm được $x=\frac{2-0{,}01}2=0{,}995$ và $y=\frac{2+0{,}01}2=1{,}005$. Phần sai không hề lớn lên.

![Hình 2. Mỗi số đọc là một đường thẳng, kết quả là giao điểm của hai đường. Bên trái, hai đường nằm gần như chồng lên nhau, và con bướm kéo giao điểm từ (1; 1) sang (2; 0). Bên phải, hai đường vuông góc với nhau.](figs/02-vi.svg)

## Con số báo trước

Có cách nào biết trước, khi con bướm chưa tới không? Ta cần một con số trả lời câu hỏi "phần sai có thể lớn lên bao nhiêu lần". Hãy đo số vòng và số đọc bằng số lớn hơn trong hai số, bỏ dấu trừ. Khi ấy cỡ của tấm biển là tổng hàng lớn nhất, như ở truyện 13.1, và cỡ này cho biết câu trả lời có thể lớn gấp mấy lần cú đẩy.

Gọi số vòng là $\mathbf x$, số đọc là $\mathbf b$, ta có $A\mathbf x=\mathbf b$. Muốn đi ngược từ số đọc về số vòng thì cần ma trận nghịch đảo:

$$A^{-1}=\begin{pmatrix}101&-100\\-100&100\end{pmatrix}$$

Những con số hàng trăm nằm sờ sờ ra đấy. Nếu số đọc sai một lượng $\mathbf e$ thì số vòng sai một lượng $A^{-1}\mathbf e$. Vậy phần sai của số vòng lớn nhiều nhất gấp $\lVert A^{-1}\rVert=101+100=201$ lần phần sai của số đọc.

Nhưng sai $1$ vòng trên hai vòng là hỏng, còn sai $1$ vòng trên một triệu vòng thì chẳng sao. Điều đáng kể là phần sai so với chính con số cần tìm, tức là sai số tương đối. Muốn có nó, ta cần thêm một dòng nữa. Vì $\mathbf b=A\mathbf x$ nên số đọc lớn nhiều nhất gấp $\lVert A\rVert$ lần số vòng, nói cách khác, số vòng không thể quá nhỏ so với số đọc: $\lVert\mathbf x\rVert\ge\lVert\mathbf b\rVert/\lVert A\rVert$. Lấy đánh giá trước chia cho đánh giá này:

$$\frac{\text{phần sai của }\mathbf x}{\text{cỡ của }\mathbf x}\le\lVert A\rVert\,\lVert A^{-1}\rVert\cdot\frac{\text{phần sai của }\mathbf b}{\text{cỡ của }\mathbf b}$$

Thừa số đứng trước gọi là **số điều kiện** của tấm biển, viết là $\kappa(A)$, đọc là "kappa của A". Sai số tương đối có thể lớn lên nhiều nhất bấy nhiêu lần. Với hai thanh sắt, số điều kiện là $2{,}01\cdot201=404{,}01$. Con bướm gây ra sai số tương đối $\frac{0{,}01}{2{,}01}$, chừng nửa phần trăm. Nhân với $404{,}01$ được $2{,}01$, nghĩa là có thể sai tới $201$ phần trăm. Thật ra đã sai $100$ phần trăm, vì $1$ thành $2$. Với cỗ máy phòng bên, $\kappa=2\cdot1=2$, nên nửa phần trăm chỉ có thể thành nhiều nhất một phần trăm.

Không tấm biển nào có số điều kiện dưới $1$. Tấm biển và nghịch đảo của nó dùng liền nhau thì chẳng làm gì cả, mà chẳng làm gì thì có cỡ $1$, nên $1=\lVert AA^{-1}\rVert\le\lVert A\rVert\,\lVert A^{-1}\rVert$.

## Báo động nhầm

Số $0{,}01$ thì Oliver nhìn thấy trước mọi người. Định thức của hai thanh là $1\cdot1{,}01-1\cdot1=0{,}01$. Tấm biển có định thức $0$ thì không có nghịch đảo, vậy định thức gần $0$ hẳn là lời báo động. Cậu định sơn điều ấy lên cửa.

Alice bảo cậu hãy thử vài tấm biển khác đã.

| Tấm biển, viết theo hàng | Định thức | Số điều kiện |
|---|---:|---:|
| $1$, $1$ và $1$, $1{,}01$ | 0,01 | 404,01 |
| vẫn tấm ấy, mọi số nhân $100$ | 100 | 404,01 |
| $0{,}01$, $0$ và $0$, $0{,}01$ | 0,0001 | 1 |
| $1$, $1$ và $1$, $-1$ | $-2$ | 2 |

Tấm thứ ba làm mọi thứ nhỏ đi một trăm lần, cả số vòng lẫn phần sai, nên chẳng có gì khó đọc hơn trước. Thế mà định thức của nó lại gần $0$ nhất. Tấm thứ hai chính là tấm thứ nhất ghi theo đơn vị phần trăm, và mối nguy vẫn y nguyên. Định thức phụ thuộc vào đơn vị. Số điều kiện thì không, vì $A$ lớn lên một trăm lần thì $A^{-1}$ nhỏ đi một trăm lần.

Oliver vẫn đúng một điều: tấm biển xấu là tấm biển gần như không có nghịch đảo. Gần đến mức nào thì số điều kiện cho biết. Hãy đổi cột thứ nhất thành $\frac{200}{201}$ và $\frac{202}{201}$. Khi ấy $\frac{200}{201}\cdot1{,}01=\frac{202}{201}\cdot1$, định thức bằng $0$, và nghịch đảo biến mất. Ở mỗi hàng ta chỉ đổi $\frac1{201}$, chừng $0{,}005$.

Đổi ít hơn thì chưa đủ. Thật vậy, nếu tấm biển đã đổi $A+E$ không có nghịch đảo thì nó đưa một cú đẩy $\mathbf v$ cỡ $1$ nào đó về vector 0. Khi ấy $A\mathbf v=-E\mathbf v$ có cỡ nhiều nhất là $\lVert E\rVert$. Nhưng $\mathbf v$ lại là $A^{-1}$ tác động lên $A\mathbf v$, nên $1\le201\cdot\lVert E\rVert$. So với cỡ của chính tấm biển, khoảng cách tới tấm biển gần nhất không có nghịch đảo đúng bằng $1/\kappa(A)$.

![Hình 3. Mọi cú đẩy có cỡ không quá 1 lấp đầy hình vuông. Tấm biển phòng bên biến nó thành hình thoi. Hai thanh sắt biến nó thành một dải mỏng đến nỗi trông như một đoạn thẳng.](figs/03-vi.svg)

## Kết quả sai mà vẫn khớp

Oliver còn một điều chưa thông. Đáng lẽ hai mặt số phải chỉ $2$ và $2{,}01$. Cậu đem kết quả sai $(2;0)$ thay vào máy lần nữa, và nhận được $2$ với $2$. So với số đọc đúng thì chỉ lệch có một phần trăm. Khớp đến thế, sao lại sai đến thế?

Phần còn thiếu khi thay kết quả vào gọi là **phần dư**. Ở đây phần dư là $(0;\ 0{,}01)$. Nó nhỏ vì tấm biển hầu như không nhận ra hai kết quả khác nhau. Từ $(1;1)$ sang $(2;0)$ là đi theo $(1;-1)$, mà tấm biển biến $(1;-1)$ thành $(0;-0{,}01)$. Tay này thêm một vòng, tay kia bớt một vòng, hai mặt số gần như đứng yên. Vậy phần dư nhỏ chỉ bảo đảm sai số nhỏ khi số điều kiện cũng nhỏ.

Nhưng phần dư lại trả lời rất thật thà một câu hỏi khác. Hãy lấy tấm biển có hai hàng $1$, $1$ và $1{,}005$, $1{,}01$. Với số đọc $2$ và $2{,}01$, kết quả đúng của tấm biển này chính là $(2;0)$, vì $1{,}005\cdot2=2{,}01$. Thế là Oliver đã trả lời đúng một câu hỏi hàng xóm, mà nhà hàng xóm chỉ cách có $0{,}005$. Phải xê dịch tấm biển ít nhất bao nhiêu để một kết quả trở thành đúng, khoảng ấy gọi là **sai số lùi** của kết quả. Đó là phần dư so với kết quả, ở đây là $\frac{0{,}01}2$.

![Hình 4. Tấm biển của hai thanh sắt và hai tấm hàng xóm, chỗ thay đổi tô màu cam. Một tấm không có nghịch đảo, còn với tấm kia thì kết quả sai lại thành đúng.](figs/04-vi.svg)

Nhờ thế mà chia lỗi được công bằng. Nếu một cách tính luôn trả lời đúng một câu hỏi ở sát bên cạnh thì không thể đòi hỏi gì hơn ở cách tính ấy. Phần còn lại là lỗi của câu hỏi, và $\kappa$ đo phần lỗi này.

## Còn lại mấy chữ số

Máy tính thông thường giữ chừng mười sáu chữ số cho mỗi số. Sai số đầu tiên nằm ở chữ số cuối cùng. Số điều kiện $1000$ có thể đẩy sai số ấy lên phía trước ba chỗ, còn $10^8$ thì đẩy lên tám chỗ. Có thể nhớ nôm na: $\kappa$ có bao nhiêu số $0$ thì mất bấy nhiêu chữ số. Đến $\kappa=10^{16}$ thì chẳng còn chữ số nào tin được.

![Hình 5. Mười sáu chữ số, và số chữ số còn tin được với ba số điều kiện.](figs/05-vi.svg)

Với tấm biển lớn, người ta không tính hẳn ma trận nghịch đảo để tìm $\kappa$, vì như thế còn tốn công hơn chính việc giải bài toán. Có những phương pháp ước lượng cỡ của $A^{-1}$ chỉ bằng vài cú đẩy thử. Một phương pháp như vậy là của W. Hager, và ở đây ta tạm tin mà chưa chứng minh.

Vậy gặp $\kappa$ lớn thì làm gì? Giữ thêm chữ số, hoặc đọc cho kỹ hơn, đều có ích. Nhưng cách hay nhất là hỏi một câu khác. Chẳng ai cấm được bướm đêm. Bà Dunmirra bèn cho tháo mặt số thứ hai ra và treo sang chỗ khác, nơi nó chỉ $x-y$. Từ đó, một con bướm nặng nửa phần trăm vòng, và cột ghi chú lại dùng để ghi những thứ cần mua ngoài chợ.

## Con đường đã đi

![Hình 6. Từ một con bướm đến con số báo trước.](figs/06-vi.svg)

::: {.verse}
**Con bướm trong sổ trực**

| Đêm qua có bướm ghé chơi,
|     Đậu trên kim nhỏ nghỉ ngơi một mình.
| Cánh mềm, bướm ngủ lặng thinh,
|     Kim đồng khẽ trĩu, vô tình lệch đi.
|
| Sáng ra tính sổ, còn ghi:
|     Tay đầu hai lượt, tay nhì thì không.
| Bác già quay đủ, mất công,
|     Đứng nghe sổ bảo mình không quay đều.
:::

Con bướm được úp cốc mang ra ngoài rồi bay đi, chẳng biết mình có lỗi gì. Alice thì còn vướng một chỗ. Từ nãy đến giờ toàn là số đọc bị sai, còn bản thân tấm biển chỉ bị đổi có một lần, mà cũng là đổi trong đầu. Nhưng tấm biển có những con số của riêng mình, các trị riêng, quyết định nó kêu thế nào về lâu về dài. Nếu có ai tựa vào tấm biển, các trị riêng có bị xô đi xa như thế không?

## Bí mật toán học

> **Số điều kiện.** Với ma trận vuông $A$ khả nghịch và một chuẩn toán tử, $\kappa(A)=\lVert A\rVert\,\lVert A^{-1}\rVert$. Luôn có $\kappa(A)\ge1$.
>
> **Số đọc sai và tấm biển sai.** Cho $A\mathbf x=\mathbf b\ne\mathbf 0$ và $(A+E)\mathbf y=\mathbf b+\mathbf e$, với $q=\kappa(A)\frac{\lVert E\rVert}{\lVert A\rVert}<1$. Khi đó
> $$\frac{\lVert\mathbf y-\mathbf x\rVert}{\lVert\mathbf x\rVert}\le\frac{\kappa(A)}{1-q}\left(\frac{\lVert E\rVert}{\lVert A\rVert}+\frac{\lVert\mathbf e\rVert}{\lVert\mathbf b\rVert}\right)$$
>
> **Khoảng cách.** Nếu $\lVert E\rVert<1/\lVert A^{-1}\rVert$ thì $A+E$ khả nghịch.
>
> **Phần dư.** Với $\mathbf r=\mathbf b-A\mathbf y$ ta có $\frac{\lVert\mathbf y-\mathbf x\rVert}{\lVert\mathbf x\rVert}\le\kappa(A)\frac{\lVert\mathbf r\rVert}{\lVert\mathbf b\rVert}$. Đo bằng độ dài thì ma trận $E$ nhỏ nhất thỏa mãn $(A+E)\mathbf y=\mathbf b$ có chuẩn $\lVert\mathbf r\rVert_2/\lVert\mathbf y\rVert_2$.

Cách đọc các ký hiệu: $\mathbf x$ là kết quả đúng, $\mathbf y$ là kết quả tìm được. $E$ là phần thay đổi của tấm biển, $\mathbf e$ là phần thay đổi của số đọc, và một phân số như $\lVert E\rVert/\lVert A\rVert$ là một thay đổi tương đối. Nếu bản thân tấm biển không sai thì $E=0$, $q=0$, và ta gặp lại công thức trong truyện.

Vì sao có $1-q$? Lấy hai phương trình trừ nhau, còn lại $A(\mathbf y-\mathbf x)=\mathbf e-E\mathbf y$. Kết quả sai $\mathbf y$ có mặt cả ở vế phải, và muốn đưa nó sang vế trái thì phải chia cho $1-q$. Nếu các thay đổi đều nhỏ thì $q$ gần $0$, và thừa số gần bằng $\kappa(A)$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số điều kiện | Con bướm nặng một vòng | Biết sai số tương đối có thể lớn lên mấy lần |
| Hai đường gần như trùng nhau | Giao điểm trượt đi xa | Hiểu vì sao tấm biển xấu |
| Định thức | Con số đổi theo đơn vị | Không dùng để báo trước được |
| Khoảng cách tới tấm biển không có nghịch đảo | Một phần 404 | Một ý nghĩa nữa của $\kappa$ |
| Phần dư | Phần còn thiếu khi thay vào | Nhỏ là tốt, miễn là $\kappa$ cũng nhỏ |
| Sai số lùi | Trả lời đúng cho nhà hàng xóm | Đánh giá cách tính, tách khỏi câu hỏi |

## Thử nghĩ xem

1. Một tấm biển có hai hàng $1$, $2$ và $2$, $3$, nghịch đảo của nó có hai hàng $-3$, $2$ và $2$, $-1$. Đo bằng số lớn nhất thì số điều kiện là bao nhiêu?
2. Số đọc trên tấm biển ấy là $3$ và $5$, kết quả là $(1;1)$. Nếu một số đọc sai $0{,}01$ thì kết quả có thể thay đổi nhiều nhất bao nhiêu so với cỡ của nó? Còn nếu số thứ hai là $5{,}01$ thì thật ra thay đổi bao nhiêu?
3. Hãy tìm một tấm biển có định thức $0{,}000001$ và số điều kiện $1$.

::: {.answers}
**Lời giải.** 1. Hai tổng hàng lớn nhất là $5$ và $5$, nên $\kappa=25$. 2. Sai số tương đối của số đọc là $\frac{0{,}01}5=0{,}002$, nên kết quả thay đổi nhiều nhất $25\cdot0{,}002=0{,}05$, tức là năm phần trăm. Với số đọc thứ hai là $5{,}01$, nghịch đảo cho phần thay đổi $(0{,}02;\ -0{,}01)$, tức là hai phần trăm. 3. Đặt $0{,}001$ vào hai chỗ trên đường chéo chính và $0$ vào hai chỗ còn lại. Định thức là $0{,}001\cdot0{,}001$. Tấm biển có cỡ $0{,}001$, nghịch đảo có cỡ $1000$, tích của hai cỡ là $1$.
:::

## Ghi chú lịch sử

**Câu chuyện ở sân ga.** Mùa hè năm 1944, Herman Goldstine tình cờ gặp John von Neumann trên sân ga Aberdeen, bang Maryland, và kể cho ông nghe về một cỗ máy tính làm được 333 phép nhân trong một giây. Năm 1947 hai người công bố bài "Numerical inverting of matrices of high order", nói về việc tính nghịch đảo của những ma trận lớn. Họ viết rằng họ muốn xác định độ chính xác và độ ổn định của một phép tính dài "đối với các sai số làm tròn".

*Nguồn: J. J. O'Connor và E. F. Robertson, "Herman Heine Goldstine", MacTutor History of Mathematics, Đại học St Andrews.*

**Người quay tay quay.** Trong chiến tranh, James Wilkinson giải phương trình bằng một cỗ máy tính cơ khí, chạy bằng cách quay một cái tay quay. Tháng 5 năm 1946 ông trở thành trợ lý của Alan Turing ở Phòng Thí nghiệm Vật lý Quốc gia tại London. Về sau, khi làm việc với máy tính điện tử, ông phát triển phép phân tích sai số lùi, và năm 1963 cuốn "Rounding Errors in Algebraic Processes" của ông ra đời.

*Nguồn: J. J. O'Connor và E. F. Robertson, "James Hardy Wilkinson", MacTutor History of Mathematics, Đại học St Andrews.*
