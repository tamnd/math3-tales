---
title: Xứ sở chỉ có số không và số một
form: 2
quote: "Mua một chiếc giày, tặng chiếc thứ hai. Đã đủ đôi thì xin đừng mở hộp."
by: "Khuyến mại trong tuần của tiệm số không và số một"
---

Ngôi nhà cuối cùng trên đường người đưa thư đi là nhà một bà cụ. Chiếc hộp ở hành lang nhà bà có bốn công tắc và mười sáu tâm trạng, trong đó chẳng có tâm trạng nào là "hơi hơi".

Cô bé Alice viết $1$ cho công tắc đang bật, $0$ cho công tắc đang tắt, nên mỗi tâm trạng của hộp là một bộ số như $(1;0;1;1)$. Bộ bốn số là một vector, nếu ta được phép cộng các bộ ấy với nhau và nhân với một số. Nhưng nhân với số nào? Không công tắc nào biết bật một nửa. Muốn biết chiếc hộp có phải là một thế giới hay không, trước hết phải biết ở đó dùng những con số nào. Từ đầu đến giờ, đó luôn là các số thực.

## Con số phải làm được những việc gì

Trong các truyện trước, những con số dùng để nhân đã phải làm bốn việc. Chúng được cộng và nhân với nhau, như trong $(a+b)\mathbf v$ và $a(b\mathbf v)$. Chúng được trừ, để có vector đối. Và chúng được chia. Bác William chia cho $3$ để tìm đường ra giếng, còn hai cái loa thì phải nhờ đến một nửa. Vậy các con số phải làm thành một hệ thống, trong đó ta cộng, trừ, nhân được, và chia được cho mọi số khác $0$, theo các quy tắc tính toán quen thuộc, và kết quả luôn nằm trong hệ thống ấy. Hệ thống như vậy gọi là một **trường**, tiếng Anh là *field*.

Các phân số làm thành một trường, các số thực cũng vậy. Các số nguyên thì không. Ở xứ số nguyên, hai đứa trẻ không thể chia đôi một cái bánh, vì không có số nguyên nào nhân đôi lên thành $1$. Một đứa được cái bánh, đứa kia được một lời giải thích.

![Hình 1. Một cái bánh và hai đứa trẻ. Có phân số thì mỗi đứa được một nửa. Chỉ có số nguyên thì không có con số ấy.](figs/01-vi.svg)

Trường bé nhất thì bé đến đâu? Phải có $0$ và $1$, và hai số này phải khác nhau. Hãy thử xoay xở với đúng hai số ấy. Hầu hết các phép tính đã rõ, vì cộng với $0$ thì không thay đổi gì, nhân với $1$ cũng không thay đổi gì. Chỉ còn một câu hỏi. $1+1$ bằng mấy? Phải là $0$ hoặc $1$, vì ngoài ra chẳng có số nào. Nếu $1+1$ bằng $1$ thì bớt $1$ ở cả hai vế, ta được $1=0$. Mà điều ấy thì đã cấm rồi. Vậy $1+1=0$.

| $a$ | $b$ | $a+b$ | $a\cdot b$ |
|---:|---:|---:|---:|
| $0$ | $0$ | $0$ | $0$ |
| $0$ | $1$ | $1$ | $0$ |
| $1$ | $0$ | $1$ | $0$ |
| $1$ | $1$ | $0$ | $1$ |

Đó là trường $\mathbb F_2$. Tổng nào, tích nào trong bảng cũng lại là $0$ hoặc $1$. Số đối của $1$ là chính $1$, vì $1+1=0$, còn chia cho $1$ thì chẳng thay đổi gì. Các quy tắc quen thuộc cũng đúng, vì chúng đúng với số chẵn và số lẻ, mà $0$ và $1$ ở đây cộng và nhân y như *chẵn* và *lẻ*. Thế là đủ cả.

Đi mua sắm ở xứ này rất lạ. Buổi sáng mua một chiếc giày, buổi chiều mua thêm một chiếc nữa, thế là không có chiếc nào. Nhưng cái công tắc thì hiểu ngay. Cộng $1$ là bấm công tắc, cộng $0$ là để yên. Bấm hai lần cũng như không bấm.

::: {.verse}
**Cửa hàng số không số một**

| Sáng mua một chiếc giày xinh,
| Chiều mua chiếc nữa cho mình đủ đôi.
| Về nhà mở hộp, than ôi,
| Một thêm một nữa, đi đời cả hai.
| Bà hàng bảo: có gì sai,
| Bật rồi lại tắt, còn ai thấy đèn?
:::

## Chiếc hộp là một thế giới

Bây giờ cộng được hai trạng thái của chiếc hộp, từng vị trí một, và ở vị trí nào cũng có $1+1=0$.

$$(1;0;1;1)+(0;1;1;0)=(1;1;0;1)$$

Hãy coi bộ số thứ hai là một bàn tay bấm công tắc thứ hai và thứ ba. Công tắc thứ ba đang bật nên tắt đi. Mười điều luật đều đúng với các bộ số như thế, vẫn vì lý do cũ: chúng đúng ở từng vị trí. Các bộ gồm $n$ chữ số $0$ hoặc $1$ làm thành một không gian vector trên $\mathbb F_2$, viết là $\mathbb F_2^{\,n}$. Chữ *trên* cho biết các số dùng để nhân lấy từ trường nào.

![Hình 2. Cộng hai trạng thái của chiếc hộp. Chỗ nào cả hai cùng là 1 thì tổng là 0.](figs/02-vi.svg)

Thế giới này không vô tận. Công tắc thứ nhất có hai vị trí, ứng với mỗi vị trí ấy công tắc thứ hai lại có hai, cứ thế tiếp tục. Vậy $n$ công tắc có $2^n$ trạng thái.

| Số công tắc | 1 | 2 | 3 | 4 | 8 | 32 |
|---|---:|---:|---:|---:|---:|---:|
| Số vector | 2 | 4 | 8 | 16 | 256 | $4\,294\,967\,296$ |

Và mỗi vector là vector đối của chính nó, vì $\mathbf v+\mathbf v=\mathbf 0$. Mặt phẳng của xứ này, $\mathbb F_2^{\,2}$, có bốn điểm. Một đường thẳng qua gốc có hai điểm, là gốc và một điểm nữa, vì chỉ nhân được với $0$ và với $1$.

![Hình 3. Toàn bộ mặt phẳng trên trường chỉ có hai số. Mặt phẳng có bốn điểm và ba đường thẳng qua 0. Các chấm chỉ cho biết hai điểm nào làm thành một đường, chứ ở giữa chẳng có gì.](figs/03-vi.svg)

Ở đây qua cổng cũng dễ hơn. Một phần của không gian phải có vector $\mathbf 0$ và mọi tổng. Cổng thứ ba hỏi về các bội, nhưng $0\mathbf v$ là $\mathbf 0$ và $1\mathbf v$ là $\mathbf v$, nên người gác cổng này chẳng còn gì để hỏi. Từ đây ta viết các bộ số ấy liền nhau, bỏ ngoặc và dấu chấm phẩy, $110$ thay cho $(1;1;0)$, và gọi là các *dãy*. Hãy lấy những dãy ba chữ số mà chữ số $1$ xuất hiện chẵn lần, là $000$, $110$, $101$ và $011$. Vector-không có trong đó. Cộng hai dãy như thế thì chỗ nào hai chữ số $1$ gặp nhau, chúng cùng biến mất, mỗi lần mất hai, nên số chữ số $1$ vẫn chẵn. Các dãy chẵn làm thành một không gian con, và đó là không gian sinh bởi $110$ và $101$.

## Bức điện có vết mực

Bà cụ ngày xưa làm ở nhà dây thép, và bà biết không gian con này dùng để làm gì. Có người muốn gửi dãy $1011$, mà dọc đường một chữ số có thể bị nhòe mực, khiến $1$ bị đọc thành $0$ hoặc ngược lại. Bà gửi đi $10111$. Chữ số thêm vào làm cho số chữ số $1$ là chẵn. Như vậy dãy nào gửi đi cũng nằm trong không gian con các dãy chẵn, và một vết mực luôn đẩy dãy ấy ra ngoài, vì số chữ số $1$ tăng hay giảm đúng một. Nhận được một dãy lẻ là biết có chỗ sai. Cách này dùng được khi có một vết mực. Có hai vết thì dãy lại quay về không gian con, và chẳng ai hay biết.

![Hình 4. Tám dãy có ba chữ số. Các dãy chẵn màu xanh. Một vết mực là một bước dọc theo cạnh, và đang ở ô xanh mà bước đi thì luôn tới một dãy lẻ.](figs/04-vi.svg)

Thế là bà biết *có* vết mực, nhưng chưa biết ở đâu. Muốn biết thì phải thêm nhiều chữ số hơn. Dãy gửi đi bây giờ có bảy chỗ, bốn chữ số $1,0,1,1$ đứng ở chỗ $3$, $5$, $6$ và $7$. Các chỗ $1$, $2$ và $4$ dành cho việc kiểm tra. Mỗi chỗ ấy đứng đầu một nhóm. Nhóm $1$ gồm các chỗ $1,3,5,7$, nhóm $2$ gồm các chỗ $2,3,6,7$, nhóm $4$ gồm các chỗ $4,5,6,7$. Trong nhóm nào, số chữ số $1$ cũng phải chẵn. Ở nhóm $1$, các chỗ $3,5,7$ đã có $1,0,1$, nên chỗ $1$ nhận $0$. Ở nhóm $2$, các chỗ $3,6,7$ đã có $1,1,1$, nên chỗ $2$ nhận $1$. Ở nhóm $4$, các chỗ $5,6,7$ đã có $0,1,1$, nên chỗ $4$ nhận $0$. Cả dãy là $0110011$.

Bây giờ cho một vết mực rơi vào chỗ $5$, và dãy nhận được là $0110111$. Người nhận xem lại từng nhóm.

| Nhóm | Xem các chỗ | Đọc được | Số chữ số $1$ | Trả lời |
|---|---|---|---|---:|
| 1 | 1, 3, 5, 7 | 0, 1, 1, 1 | lẻ | $1$ |
| 2 | 2, 3, 6, 7 | 1, 1, 1, 1 | chẵn | $0$ |
| 4 | 4, 5, 6, 7 | 0, 1, 1, 1 | lẻ | $1$ |

Cộng tên của các nhóm lẻ lại, $1+4=5$, lần này dùng phép cộng bình thường. Vết mực ở chỗ $5$. Alice lấy ngón tay cái bôi thử lần lượt cả bảy chỗ, và lần nào các nhóm cũng gọi đúng chỗ ấy. Các nhóm được lập ra để làm việc này mà. Mỗi chỗ từ $1$ đến $7$ là tổng của vài số trong ba số $1$, $2$, $4$ theo đúng một cách, và được xếp vào đúng những nhóm ấy. Vết mực ở chỗ $5=1+4$ làm hỏng nhóm $1$ và nhóm $4$, không động đến nhóm nào khác. Mà biết chỗ sai là biết cách sửa, vì chỉ còn một chữ số khác để thay vào.

Rồi Alice dùng cả hai ngón cái, bôi chỗ $5$ và chỗ $6$. Nhóm $4$ bị hỏng hai lần nên trông vẫn chẵn, nhóm $1$ và nhóm $2$ thì lẻ, thế là người nhận sẽ đem sửa chỗ $3$, một chỗ vốn đang đúng. Vậy chỉ được tin cách này khi có nhiều nhất một chữ số sai.

![Hình 5. Bảy chỗ và ba nhóm. Vết mực ở chỗ 5 nằm trong nhóm 1 và nhóm 4.](figs/05-vi.svg)

Chuyện này ta gặp rồi. Ba lần kiểm tra là ba phương trình có vế phải bằng $0$, gộp lại thành một cỗ máy có bảy khe vào và ba cửa ra.

$$H=\begin{pmatrix}1&0&1&0&1&0&1\\0&1&1&0&0&1&1\\0&0&0&1&1&1&1\end{pmatrix}$$

Mỗi hàng có chữ số $1$ ở đúng các chỗ của một nhóm. Các dãy đúng làm thành không gian nghiệm của $H$, lần này là trên $\mathbb F_2$, còn $1,0,1$ là thứ $H$ trả ra khi bỏ vào dãy có vết mực.

## Những gì phải để lại

Tổ hợp tuyến tính, không gian sinh, không gian con, không gian cột và không gian nghiệm chỉ cần bốn phép tính. Sang trường nào cũng mang theo được, cả các chứng minh nữa. Nhưng có những thứ quen tay lại không theo ta sang $\mathbb F_2$. Ở đây không có độ dài và góc. Nếu thử kiểm tra góc vuông như với mũi tên thường, nghĩa là nhân từng vị trí rồi cộng lại, thì $(1;1)$ cho $1+1=0$, và hóa ra mũi tên này vuông góc với chính mình. Ở đây cũng chẳng có gì "ở giữa", vì giữa $0$ và $1$ chẳng có số nào. Và không được chia đôi, vì $2=1+1=0$. Thế nên cách tách hai cái loa đến đây thì hỏng. Ở đây $-d=d$, nên cặp đối nhau $(d;-d)$ nào cũng là cặp $(d;d)$ gồm hai số bằng nhau.

![Hình 6. Những gì đi theo được sang trường có hai số, và những gì phải ở lại biên giới.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ chiếc hộp công tắc đến một bức điện được sửa đúng.](figs/07-vi.svg)

Vậy những con số dùng để nhân không nhất thiết phải là số thực. Chúng phải làm thành một trường, và chiếc hộp ở hành lang, trên trường chỉ có hai số, là một thế giới gồm mười sáu vector. Người đưa thư giao lá thư cuối cùng, bấm cả bốn công tắc, bấm lại lần nữa, và mọi thứ y như trước khi ông đến.

Alice dốc hết túi ra bàn trong xưởng. Mũi tên nhặt suốt cả chương nằm đó, và lúc này cô ngờ rằng không phải mũi tên nào cũng cần. Bỏ được những mũi tên nào mà vẫn đi được khắp nơi?

## Bí mật toán học

> **Định nghĩa.** Một **trường** là một tập hợp số có $0\neq1$, trong đó ta cộng, trừ, nhân được, và chia được cho mọi số khác $0$, sao cho các quy tắc quen thuộc vẫn đúng: $a+b=b+a$, $ab=ba$, $(a+b)+c=a+(b+c)$, $(ab)c=a(bc)$, $a(b+c)=ab+ac$, $0+a=a$ và $1a=a$. **Không gian vector trên trường** $F$ được định nghĩa bằng chính mười điều luật như trước, với các số dùng để nhân lấy từ $F$.
>
> **Ví dụ.** $\mathbb F_2=\{0,1\}$ với $1+1=0$ là một trường, và $\mathbb F_2^{\,n}$ là một không gian vector trên trường ấy, có $2^n$ vector. Một tập con của $\mathbb F_2^{\,n}$ là không gian con khi và chỉ khi có $\mathbf 0$ và có tổng của hai phần tử bất kỳ của mình.
>
> **Định lý.** Giả sử người ta gửi đi một dãy có bảy chữ số thỏa mãn ba lần kiểm tra ở Hình 5, và giả sử khi đến nơi có nhiều nhất một chữ số sai. Nếu cả ba câu trả lời là $0$ thì không có chữ số nào sai. Nếu không, tổng $1a+2b+4c$ là chỗ của chữ số sai, với $a$, $b$, $c$ là câu trả lời của các nhóm $1$, $2$ và $4$.

Cách đọc ký hiệu: chữ $F$ là chữ đầu của *field*, số $2$ nhỏ ở dưới cho biết trường có mấy số, còn chữ $n$ nhỏ ở trên cho biết bộ số có mấy vị trí.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trường | Hai đứa trẻ và một cái bánh | Biết số nào được dùng để nhân với vector |
| $1+1=0$ | Công tắc bấm hai lần | Làm tính với bật và tắt |
| $\mathbb F_2^{\,n}$ | Chiếc hộp có $n$ công tắc | Coi các dãy chữ số $0$ và $1$ là vector |
| Các dãy chẵn | Một vết mực đẩy dãy ra khỏi không gian con | Nhận ra có lỗi |
| Ba nhóm | Vết mực nằm ở chỗ các nhóm lẻ gặp nhau | Tìm ra lỗi và sửa |
| Những gì phải để lại | Biên giới, và các góc đứng ở bên kia | Không dùng một hình vẽ ở nơi nó không còn đúng |

## Thử nghĩ xem

1. Đồng hồ có bốn giờ mang các số $0,1,2,3$, và trên đó $2+2=0$. Hệ thống này có phải là một trường không?
2. Với mã có bảy chỗ, người ta nhận được dãy $1000110$, trong đó có nhiều nhất một chữ số sai. Dãy gửi đi là dãy nào, và người gửi muốn nói bốn chữ số nào?
3. Những dãy ba chữ số mà chữ số $1$ xuất hiện *lẻ* lần có làm thành không gian con của $\mathbb F_2^{\,3}$ không?

::: {.answers}
**Lời giải.** 1. Không. Phải chia được $1$ cho $2$, nhưng trên đồng hồ này hai lần $0,1,2,3$ là $0,2,0,2$, không bao giờ là $1$. 2. Nhóm 1 đọc được $1,0,1,0$, có hai chữ số $1$, chẵn. Nhóm 2 đọc được $0,0,1,0$, có một chữ số $1$, lẻ. Nhóm 4 đọc được $0,1,1,0$, lại chẵn. Vậy chỗ $2$ sai, và dãy gửi đi là $1100110$. Vết mực rơi đúng vào một chữ số kiểm tra, còn bốn chữ số ở các chỗ $3,5,6,7$ là $0110$. 3. Không. Thiếu vector-không, và tổng của hai dãy lẻ là một dãy chẵn.
:::

## Ghi chú lịch sử

**Sáng thứ hai không có gì để nộp.** Năm 1947, Richard Hamming giao cho máy tính ở Bell Labs một bài toán chạy qua cuối tuần. Đồng nghiệp đang cần kết quả, nhưng đến thứ hai ông phát hiện máy đã tính sai ngay từ đoạn đầu, và ông không có gì để đưa cho họ. Máy thêm vào mỗi khối một chữ số để tổng các chữ số của khối là chẵn, nhờ vậy nhận ra được lỗi. Hamming nghĩ, nếu máy biết là có lỗi thì hẳn cũng phải biết được lỗi ở đâu. Bài báo của ông về các mã phát hiện và sửa lỗi ra mắt tháng 4 năm 1950. Những mã như mã bảy chỗ trong truyện này được gọi là mã Hamming.

*Nguồn: "Richard Wesley Hamming", MacTutor History of Mathematics Archive, Đại học St Andrews.*
