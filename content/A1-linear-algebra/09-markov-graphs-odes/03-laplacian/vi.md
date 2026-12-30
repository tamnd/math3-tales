---
title: Những cây cầu biết càu nhàu
form: 2
quote: "Đảo chúng tôi là đất liền. Xin cho biết trước thứ Sáu, ba hòn đảo kia liệu có ấm lên được không."
by: "Thư của Hội đồng, cả bốn đảo cùng ký"
---

Giữa sông có bốn hòn đảo, và đảo nào cũng tự nhận mình là đất liền. Đó là đảo Cò, đảo Ngỗng, đảo Sậy và đảo Hành. Năm cây cầu nối các đảo với nhau. Lễ khánh thành cây cầu nào cũng có một bài diễn văn chúc mừng mấy hòn đảo xa xôi từ nay được nối vào đất liền.

Người kỹ sư trẻ mua tờ báo tên là Rowan. Rowan trông coi những cây cầu, và lúc nào cũng đeo quả dọi ở cổ như người ta đeo dây chuyền, để bất cứ lúc nào cũng biết đâu là phía dưới. Mùa đông ấy Rowan được giao thêm việc mới. Mỗi đảo có một nhà tắm công cộng, nhưng chỉ nhà tắm ở đảo Cò có lò. Hôm khai trương, người ta đốt lò đúng một lần. Nước ở đảo Cò lên tới $80$ độ, không ai dám xuống. Ở ba đảo kia nước vẫn $20$ độ, không ai muốn xuống.

Dưới mỗi cây cầu có một đường ống cho nhiệt truyền từ bể này sang bể kia. Hội đồng của bốn "đất liền" gửi cho Rowan một lá thư chỉ có một câu hỏi: rồi các bể có ấm bằng nhau không? Xin trả lời trước thứ Sáu.

Hôm ấy đã là thứ Năm, mà xem hết các đường ống thì mất một tuần. Nhưng Rowan có tờ báo in hình vẽ của cô bé Alice, bốn chấm và năm nét, nên tìm đến hỏi cô xem hình ấy kể được những gì.

## Tấm bản đồ không có nước

Trước hết, họ xem hình vẽ đã bỏ đi những gì. Trong hình không có chiều dài của cầu, không có diện tích của đảo, cũng không thấy sông chảy lối nào. Có thể kéo các chấm đi chỗ khác, uốn cong các nét. Miễn là mỗi nét vẫn nối đúng hai chấm cũ thì đối với nhiệt, đó vẫn là một bản đồ.

![Hình 1. Dòng sông và hai cách vẽ. Cả ba cùng cho biết đảo nào nối với đảo nào.](figs/01-vi.svg)

Một hình như thế gọi là **đồ thị**. Mỗi chấm là một **đỉnh**, mỗi nét là một **cạnh**. Trong toán học đã có một thứ khác mang tên đồ thị, là đường cong của một hàm số. Hai thứ ấy chỉ trùng tên mà thôi.

Alice ghi đồ thị vào các bảng số, với những chữ cái mới. Bảng thứ nhất là $A$, có số $1$ nếu hai đảo có cầu nối và số $0$ nếu không. Bảng này là **ma trận kề**, vì nó ghi ai ở kề ai. Bảng thứ hai là $D$, chỉ có số trên đường chéo chính: mỗi đảo có mấy cây cầu. Số cầu ấy gọi là **bậc** của đỉnh. Rồi cô lấy bảng thứ hai trừ bảng thứ nhất,

$$L=D-A,$$

và được **ma trận Laplace** của đồ thị.

![Hình 2. Các ma trận D, A và L của bốn hòn đảo. Trong L, mỗi đảo có số cầu của mình, và −1 cho mỗi đảo kề bên.](figs/02-vi.svg)

Rowan không hiểu sao lại có người muốn lấy số cầu trừ đi hàng xóm. Alice viết bốn nhiệt độ thành một cột, gọi là $\mathbf u$, rồi nhân:

$$L\mathbf u=\begin{pmatrix}3&-1&-1&-1\\-1&2&0&-1\\-1&0&2&-1\\-1&-1&-1&3\end{pmatrix}\begin{pmatrix}80\\20\\20\\20\end{pmatrix}=\begin{pmatrix}180\\-60\\-60\\-60\end{pmatrix}.$$

## Bể nước lạnh cảm thấy gì

Hãy nhìn hàng của đảo Ngỗng. Hàng ấy lấy hai lần nhiệt độ của chính đảo Ngỗng, trừ nhiệt độ đảo Cò, trừ nhiệt độ đảo Hành. Hai lần tức là mỗi cây cầu một lần, nên có thể chia ra như sau:

$$2\cdot20-80-20=(20-80)+(20-20)=-60.$$

Vậy mỗi hàng cộng các độ chênh giữa một bể và những bể kề bên, mỗi cây cầu một độ chênh. Phép trừ lúc nãy là để làm việc ấy. Cả thành phố rộng thế, mà một bể nước chỉ cảm thấy mấy độ chênh này. Đảo Cò ấm hơn mỗi đảo trong ba đảo kề bên $60$ độ, nên nhận số $180$, và mất nhiệt. Ba đảo kia có số $-60$ và được nhận thêm nhiệt.

Rowan thì biết rõ các đường ống. Cứ mười lăm phút, một phần mười độ chênh giữa hai đầu cầu được truyền qua. Đảo Cò mất $18$ độ, mỗi đảo kia thêm $6$ độ, và Alice viết được một lượt thành

$$\mathbf u_{\text{mới}}=\mathbf u-\tfrac1{10}L\mathbf u.$$

| Lượt | Cò | Ngỗng | Sậy | Hành | Trung bình |
|---:|---:|---:|---:|---:|---:|
| 0 | 80,0 | 20,0 | 20,0 | 20,0 | 35 |
| 1 | 62,0 | 26,0 | 26,0 | 26,0 | 35 |
| 2 | 51,2 | 29,6 | 29,6 | 29,6 | 35 |
| 5 | 38,5 | 33,8 | 33,8 | 33,8 | 35 |
| 10 | 35,3 | 34,9 | 34,9 | 34,9 | 35 |

Trung bình không bao giờ đổi, vì đầu này của ống mất bao nhiêu thì đầu kia được bấy nhiêu. (Bốn bể to như nhau.) Ta gặp lại người quen cũ. Gọi $I$ là ma trận đơn vị, ma trận giữ nguyên mọi thứ, thì $I-\tfrac1{10}L$ không có số âm nào và mỗi cột cộng lại bằng $1$. Hơi nóng đi trong thành phố đúng như ông Arthur ngày trước, và trạng thái dừng ở đây là $35$ độ trong mỗi bể.

Nhưng mỗi lượt không được quá dài. Nếu thay $\tfrac1{10}$ bằng $1$ thì chỉ sau một lượt, đảo Cò mất $180$ độ và còn $-100$ độ, chẳng ai gọi thế là bể tắm. Quy tắc này chỉ dùng được khi mỗi lượt đủ ngắn.

![Hình 3. Bốn bể lúc đầu, sau một lượt và sau năm lượt. Đường đứt nét là mức trung bình.](figs/03-vi.svg)

## Lời than của cây cầu

Đêm thứ Năm Rowan không ngủ được, bèn ra đi dạo trên cầu, một tai áp vào lan can. Cây cầu từ đảo Cò sang đảo Ngỗng đang càu nhàu. Cầu sang đảo Sậy cũng vậy, cầu sang đảo Hành cũng vậy. Hai cây cầu còn lại thì ngủ.

::: {.verse}
**Lời than của cây cầu**

| Chân này ngâm nước nóng,
| Chân kia lạnh ngắt rồi.
| Hai chân còn cãi cọ,
| Ngủ làm sao được, trời!
|
| Cùng nóng, tôi ngủ kỹ,
| Cùng lạnh, cũng ngủ say.
| Chỉ khi hai chân lệch,
| Tôi mới gắt đêm ngày.
:::

Thành phố ấm hay lạnh, cây cầu không quan tâm. Cầu chỉ để ý độ chênh giữa hai đầu mình, và chênh nhiều thì khó chịu hơn chênh ít rất nhiều: tiếng càu nhàu bằng bình phương của độ chênh. Cầu Cò và Ngỗng càu nhàu $(80-20)^2=3600$. Cầu Ngỗng và Hành càu nhàu $0$. Cả năm cầu cộng lại là $10\,800$, và sau một lượt chỉ còn $3888$.

![Hình 4. Tiếng càu nhàu của từng cây cầu, lúc đầu và sau một lượt. Cầu nối hai bể ấm bằng nhau thì im lặng.](figs/04-vi.svg)

Tiếng ồn ấy có một công thức ngắn, và nhờ công thức này mà $L$ có ích đến thế:

$$\mathbf u^{\mathsf T}L\mathbf u=\text{tổng của }(u_i-u_j)^2\text{ trên mọi cạnh}.$$

Chữ $\mathsf T$ nhỏ ở trên đặt cột $\mathbf u$ nằm ngang thành một hàng. Vế trái lấy mỗi số của $L\mathbf u$ nhân với nhiệt độ của đảo ấy, rồi cộng bốn tích lại: $80\cdot180-3\cdot20\cdot60=10\,800$.

Vì sao đó lại là tiếng ồn của các cây cầu? Hãy theo dõi một cây cầu nối đảo $i$ với đảo $j$. Trong $L\mathbf u$, cầu ấy góp $u_i-u_j$ vào chỗ của đảo $i$, và $u_j-u_i$ vào chỗ của đảo $j$. Nhân phần thứ nhất với $u_i$, phần thứ hai với $u_j$, rồi cộng lại thì được $(u_i-u_j)^2$. Cầu nào cũng thế.

Cũng có thể cho mỗi cây cầu một hàng riêng, ghi $1$ ở một đầu và $-1$ ở đầu kia. Bảng này là **ma trận liên thuộc** $B$. Khi ấy $B\mathbf u$ là danh sách các độ chênh:

$$B\mathbf u=\begin{pmatrix}1&-1&0&0\\1&0&-1&0\\1&0&0&-1\\0&1&0&-1\\0&0&1&-1\end{pmatrix}\begin{pmatrix}80\\20\\20\\20\end{pmatrix}=\begin{pmatrix}60\\60\\60\\0\\0\end{pmatrix}.$$

Tiếng ồn là tổng các bình phương của chúng, và $L=B^{\mathsf T}B$. Đầu nào ghi $1$ cũng được, vì bình phương rồi thì dấu không còn. Nhờ vậy mà bác thợ in thiếu đầu mũi tên cũng chẳng sao.

## Sáu cây cầu vẫn chưa đủ

Tổng các bình phương không bao giờ âm, và chỉ bằng $0$ khi từng bình phương đều bằng $0$. Vậy thành phố chỉ im lặng khi hai đầu của mỗi cây cầu ấm bằng nhau. Khi ấy hai bể có cầu nối thì bằng nhau, hàng xóm của hàng xóm cũng bằng, cứ thế lan tới mọi nơi đi bộ đến được. Còn khi có một cây cầu càu nhàu thì nhiệt còn truyền qua cầu ấy, và nếu mỗi lượt đủ ngắn thì tiếng ồn cứ nhỏ dần. (Mục sau sẽ cho thấy vì sao.) Câu hỏi về các bể tắm được trả lời ở đây. Nếu từ mỗi đảo đi bộ được đến mọi đảo khác thì mọi bể tiến gần bao nhiêu cũng được tới cùng một nhiệt độ. Nếu không, mỗi phần tiến tới một nhiệt độ riêng.

"Thế thì yên tâm rồi," Oliver nói. "Mình có bao nhiêu là cầu. Nhiều cầu thì thành phố phải dính liền chứ."

Rowan cho cậu xem bản vẽ sáu hòn đảo khác ở phía thượng nguồn. Bản vẽ có sáu cây cầu.

![Hình 5. Sáu cây cầu thành hai vòng ba đảo, và năm cây cầu nối thành một hàng. Bản vẽ thứ nhất rời ra hai phần. Các bản vẽ khác trong bảng bên dưới thì không vẽ ở đây.](figs/05-vi.svg)

Theo bản vẽ thứ nhất, một bể $80$ độ ở đảo đầu tiên làm cả vòng của mình ấm tới $40$ độ, còn ba đảo kia mãi mãi $20$ độ. Bản vẽ thứ hai ít hơn một cây cầu mà lại dính liền. Sáu hòn đảo cần ít nhất năm cây cầu, nhưng còn phải xem cầu bắc ở đâu.

Mỗi phần dính liền của đồ thị gọi là một **thành phần liên thông**. Và ma trận đếm được các phần ấy. $L\mathbf u=\mathbf 0$ nghĩa là thành phố đã yên, mà khi yên thì mỗi phần được tự chọn nhiệt độ, nhưng chỉ một nhiệt độ thôi. Vậy có bao nhiêu phần thì có bấy nhiêu số được tự do chọn. Nói theo chương trước: đồ thị có bao nhiêu phần thì $L$ có bấy nhiêu trị riêng $0$. Với hai vòng ba đảo, các trị riêng là $0;\ 0;\ 3;\ 3;\ 3;\ 3$. Với bốn đảo của chúng ta là $0;\ 2;\ 4;\ 4$, chỉ có một số $0$. Rowan viết được câu trả lời cho Hội đồng mà chưa phải ướt ủng.

## Cây cầu gánh cả thành phố

Số $0$ đầu tiên lúc nào cũng có. Trị riêng thứ hai, $\lambda_2$, không chỉ trả lời có hay không. Với bốn đảo của chúng ta, $\lambda_2$ bằng $2$, và nhân một lần là kiểm tra được. Cho đảo Ngỗng cao hơn mức trung bình một độ, đảo Sậy thấp hơn một độ, hai đảo còn lại đúng bằng mức trung bình:

$$L\begin{pmatrix}0\\1\\-1\\0\end{pmatrix}=\begin{pmatrix}0-1+1-0\\0+2-0-0\\0+0-2-0\\0-1+1+0\end{pmatrix}=\begin{pmatrix}0\\2\\-2\\0\end{pmatrix}=2\begin{pmatrix}0\\1\\-1\\0\end{pmatrix}.$$

Nhân xong, ta gặp lại đúng hình mẫu cũ, chỉ to gấp đôi. Vậy đó là một vector riêng, với trị riêng $2$. Mỗi lượt lấy đi $\tfrac1{10}L\mathbf u$, ở đây là $\tfrac2{10}$ của hình mẫu, và phần còn lại vẫn là hình mẫu ấy, chỉ nhỏ hơn. Nhiệt độ các bể lúc nào cũng là mức trung bình cộng với những hình mẫu như thế (Chương 12 sẽ kể vì sao), và mỗi lượt, mỗi hình mẫu mất một phần bằng $\tfrac1{10}$ trị riêng của mình. Vậy hình mẫu của $\lambda_2$ mất đi chậm nhất.

Nếu $\lambda_2$ nhỏ thì đồ thị sắp rời thành nhiều phần. Trong bảng dưới đây, bể thứ nhất lúc đầu $80$ độ, nằm ở đầu hàng hoặc ở xa cây cầu nối hai vòng, còn năm bể kia $20$ độ.

| Sáu hòn đảo | Số cầu | $\lambda_2$ | Số lượt để các bể chênh nhau dưới 1 độ |
|---|---:|---:|---:|
| Hai vòng ba đảo | 6 | 0 | không bao giờ |
| Một hàng | 5 | 0,27 | 134 |
| Hai vòng và một cầu nối ở giữa | 7 | 0,44 | 73 |
| Một vòng sáu đảo | 6 | 1 | 36 |
| Đảo nào cũng nối với nhau | 15 | 6 | 5 |

Lý do lại nằm ở tiếng ồn. Giả sử một nửa số đảo ấm, nửa kia lạnh. Nếu chỉ có một cây cầu nối hai nửa thì chỉ cầu ấy càu nhàu, nên thành phố có thể rất không đều mà vẫn gần như im lặng. Nếu có hai nửa như thế, vector riêng ứng với $\lambda_2$ sẽ chỉ ra hai nửa ấy. Trong bản vẽ hai vòng một cầu, vòng này mang các số $0{,}46$, $0{,}46$ và $0{,}26$, vòng kia mang đúng các số ấy với dấu trừ. Trong mỗi vòng, độ chênh nhiều nhất là $0{,}20$, còn qua cầu thì chênh tới $0{,}52$. Đó là cây cầu Rowan nên kiểm tra trước hết.

![Hình 6. Vector riêng ứng với λ₂ khi hai vòng có một cầu nối. Dấu chỉ đổi ở cây cầu yếu.](figs/06-vi.svg)

| Đỉnh | Cạnh | $L$ cho biết điều gì |
|---|---|---|
| Bể tắm | Đường ống | Nhiệt lan ra thế nào, và chỗ nào nhiệt không tới được |
| Người | Tình bạn | Nhóm nào gần như chỉ chơi với nhau |
| Chấm của một bức ảnh | Hai chấm nằm cạnh nhau và giống nhau | Vật này hết ở đâu, vật kia bắt đầu ở đâu |

Ma trận này không biết được mọi chuyện. Với ma trận, cầu nào cũng tốt như cầu nào. Nếu ống to ống nhỏ khác nhau thì phải ghi độ rộng của ống vào chỗ số $1$, rồi mọi việc lại làm như trước.

## Con đường đã đi

![Hình 7. Từ tấm bản đồ đến câu trả lời. Mọi việc đều đi qua độ chênh giữa hai đỉnh kề nhau.](figs/07-vi.svg)

Thứ Sáu, Hội đồng nhận được thư trả lời: có, ở ba mươi lăm độ, vì từ mỗi đảo đều đi bộ được đến mọi đảo khác. Cuối thư Rowan chép thêm một bài thơ, theo yêu cầu của các cây cầu:

::: {.verse}
**Lời những cây cầu**

| Đảo mình có mấy cây cầu,
| Trừ đi hàng xóm, bắt đầu thế thôi.
| Mỗi hàng cộng lại mà coi:
| Chênh bao nhiêu độ với nơi kề bên.
| Bình phương, cộng hết, đừng quên,
| Tổng mà hết sạch, cầu liền ngủ khuya.
| Đếm xem mấy số 0 kia,
| Bấy nhiêu là mảnh tách lìa nhau ra.
| Số sau nhỏ xíu, ấy là
| Chỉ vài cầu níu chúng ta khỏi rời.
:::

Còn một điều làm Rowan băn khoăn. Quy tắc nói theo từng lượt. Cứ mười lăm phút, nhiệt nhảy qua cầu một cái, rồi hình như ngồi xuống chờ lượt sau. Nhưng nước đâu có đeo đồng hồ. Giữa hai tiếng tích tắc thì chuyện gì xảy ra?

## Bí mật toán học

> **Ma trận Laplace:** $L=D-A$, trong đó $A$ là ma trận kề của một đồ thị không có khuyên và $D$ có các bậc trên đường chéo chính. Hàng $i$ của $L\mathbf u$ là tổng các hiệu $u_i-u_j$ với mọi đỉnh $j$ kề với $i$.
>
> **Tổng các bình phương:** $\mathbf u^{\mathsf T}L\mathbf u=\sum_{\{i,j\}\in E}(u_i-u_j)^2\ge0$, và $L=B^{\mathsf T}B$, trong đó $B$ là ma trận liên thuộc với chiều của các cạnh chọn tùy ý.
>
> **Thành phần liên thông:** $L\mathbf u=\mathbf 0$ khi và chỉ khi $\mathbf u$ có một giá trị duy nhất trên mỗi thành phần liên thông. Trị riêng $0$ xuất hiện đúng bằng số thành phần liên thông.
>
> **Trị riêng thứ hai:** với $0=\lambda_1\le\lambda_2\le\dots\le\lambda_n$, đồ thị liên thông khi và chỉ khi $\lambda_2>0$.

Chữ $E$ là tập hợp các cạnh, còn dấu $\sum$ bảo ta cộng các bình phương, mỗi cạnh $\{i,j\}$ một số. **Khuyên** là cây cầu đi từ một đảo về chính đảo ấy. Các trị riêng được xếp từ nhỏ đến lớn, số nào xuất hiện hai lần thì viết hai lần.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đồ thị | Chấm và nét, không có nước | Chỉ giữ lại ai nối với ai |
| Ma trận Laplace $L=D-A$ | Bể nước cảm thấy các bể kề bên | Cộng các độ chênh ở mỗi nơi |
| $\mathbf u^{\mathsf T}L\mathbf u$ | Những cây cầu càu nhàu | Đo xem cả đồ thị không đều đến mức nào |
| Trị riêng $0$ | Hai vòng đảo, mỗi vòng ấm một kiểu | Đếm số phần mà không phải đi bộ |
| $\lambda_2$ và vector riêng | Một cây cầu giữa bên dương và bên âm | Tìm chỗ yếu, và biết bao lâu thì đều |

## Thử nghĩ xem

1. Bản vẽ của mười hòn đảo có ma trận Laplace với trị riêng $0$ xuất hiện ba lần. Phải xây thêm ít nhất mấy cây cầu để đi bộ được khắp nơi?
2. Cả bốn bể cùng ấm thêm $10$ độ. $L\mathbf u$ thay đổi thế nào, tiếng ồn thay đổi thế nào?
3. Cộng các số trên đường chéo chính của $L$. Từ tổng ấy, làm sao biết có bao nhiêu cây cầu?

::: {.answers}
**Lời giải.** 1. Hai. Có ba phần, và mỗi cây cầu mới gộp được hai phần thành một. 2. Cả hai đều giữ nguyên. Ở đây chỉ tính các độ chênh, mà độ chênh nào cũng vẫn như cũ. 3. Chia đôi tổng ấy. Trên đường chéo chính là các bậc, và cây cầu nào cũng được đếm ở cả hai đầu. Với bốn hòn đảo, $3+2+2+3=10$, và có năm cây cầu.
:::

## Ghi chú lịch sử

**Một từ đến từ hóa học.** Các nhà hóa học thế kỷ mười chín vẽ phân tử thành những chữ cái có nét nối. Tháng 2 năm 1878, James Joseph Sylvester viết trên tạp chí *Nature* rằng một số công thức đại số có thể biểu diễn bằng "một graph" (đồ thị) giống hệt hình vẽ phân tử như thế. Mãi về sau mới có cuốn sách đầu tiên chỉ viết về đồ thị. Dénes König xuất bản nó năm 1936, hai trăm năm sau bài báo của Euler về bảy cây cầu ở Königsberg. Trong một phân tử, cũng như trên bản đồ của Rowan, chỉ cần biết cái gì nối với cái gì.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (G)", MacTutor.*

**Chàng sinh viên và những dòng điện.** Gustav Kirchhoff còn là sinh viên ở Königsberg khi công bố các định luật về dòng điện, năm 1845. Một định luật nói về điểm mà nhiều dây dẫn gặp nhau: tổng các dòng điện đi vào điểm ấy bằng tổng các dòng điện đi ra. Ta hãy đặt điện thế vào các đỉnh của một đồ thị, và cho dòng điện trong mỗi dây bằng hiệu điện thế giữa hai đầu dây. Khi ấy mỗi hàng của $L\mathbf u$ là dòng điện rời khỏi một đỉnh, và định luật nói rằng nó bằng $0$ ở những đỉnh không nối với nguồn điện. Cũng như vậy, hàng của đảo Ngỗng cộng lượng nhiệt rời khỏi bể tắm ở đó.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gustav Robert Kirchhoff", MacTutor.*
