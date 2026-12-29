---
title: Xứ sở chỉ có số không và số một
form: 2
---

Chiếc hộp ở hành lang ngôi nhà cuối phố có bốn công tắc và mười sáu tâm trạng, trong đó không có tâm trạng nào là "hơi hơi".

Alice viết $1$ cho công tắc đang bật, $0$ cho công tắc đang tắt, nên mỗi tâm trạng của hộp là một danh sách như $(1;0;1;1)$. Danh sách bốn số là một vector, nếu ta được phép cộng các danh sách ấy và nhân chúng với một số. Nhưng nhân với số nào? Không công tắc nào biết bật một nửa. Muốn biết chiếc hộp có phải là một thế giới hay không, trước hết phải biết nó dùng những con số nào. Từ đầu đến giờ, đó luôn là các số thực. Chưa ai hỏi đến những số khác.

## Con số phải làm được những việc gì

Trong các truyện trước, những con số dùng để nhân đã phải làm bốn việc. Chúng được cộng và nhân với nhau, như trong $(a+b)\mathbf v$ và $a(b\mathbf v)$. Chúng được trừ, để có vector đối. Và chúng được chia. Bác William chia cho $3$ để tìm đường ra giếng, còn hai cái loa thì phải nhờ đến một nửa. Vậy các con số phải làm thành một hệ thống, trong đó ta cộng, trừ, nhân và chia được cho mọi số khác $0$, theo các quy tắc tính toán quen thuộc, và kết quả luôn nằm trong hệ thống ấy. Hệ thống như vậy gọi là một **trường**, tiếng Anh là *field*.

Các phân số làm thành một trường, các số thực cũng vậy. Các số nguyên thì không. Ở xứ số nguyên, hai đứa trẻ không thể chia đôi một cái bánh, vì không có số nguyên nào nhân đôi lên thành $1$. Một đứa được cái bánh, đứa kia được một lời giải thích.

![Hình 1. Một cái bánh và hai đứa trẻ. Có phân số thì mỗi đứa được một nửa. Chỉ có số nguyên thì không có con số ấy.](figs/01-vi.svg)

Một trường nhỏ nhất có thể nhỏ đến đâu? Nó cần $0$ và $1$, và hai số này phải khác nhau. Hãy thử xoay xở với đúng hai số ấy. Hầu hết các phép tính đã rõ, vì cộng với $0$ thì không thay đổi gì, nhân với $1$ cũng không thay đổi gì. Chỉ còn một câu hỏi. $1+1$ bằng mấy? Phải là $0$ hoặc $1$, vì ngoài ra chẳng có số nào. Nếu $1+1$ bằng $1$ thì bớt $1$ ở cả hai vế, ta được $1=0$. Điều này đã bị cấm. Vậy $1+1=0$.

| $a$ | $b$ | $a+b$ | $a\cdot b$ |
|---:|---:|---:|---:|
| $0$ | $0$ | $0$ | $0$ |
| $0$ | $1$ | $1$ | $0$ |
| $1$ | $0$ | $1$ | $0$ |
| $1$ | $1$ | $0$ | $1$ |

Đó là trường $\mathbb F_2$. Nó có đủ mọi thứ cần thiết. Số đối của $1$ là chính $1$, vì $1+1=0$, còn chia cho $1$ thì chẳng có gì khó.

Đi mua sắm ở xứ này rất lạ. Buổi sáng mua một chiếc giày, buổi chiều mua thêm một chiếc nữa, thế là không có chiếc nào. Chữ *đôi* ở đó nghĩa là "không có gì", và ai cũng nhảy lò cò. Nhưng cái công tắc thì hiểu ngay. Cộng $1$ là bấm công tắc, cộng $0$ là để yên. Bấm hai lần cũng như không bấm.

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

Hãy coi danh sách thứ hai là một bàn tay bấm công tắc thứ hai và thứ ba. Công tắc thứ ba đang bật nên tắt đi. Mười điều luật đều đúng với các danh sách như thế, vẫn vì lý do cũ: chúng đúng ở từng vị trí. Các danh sách gồm $n$ số không và số một là một không gian vector trên $\mathbb F_2$, viết là $\mathbb F_2^{\,n}$. Chữ *trên* cho biết các số dùng để nhân lấy từ trường nào.

![Hình 2. Cộng hai trạng thái của chiếc hộp. Chỗ nào cả hai cùng là một thì tổng là không.](figs/02-vi.svg)

Thế giới này không vô tận. Công tắc thứ nhất có hai vị trí, ứng với mỗi vị trí ấy công tắc thứ hai lại có hai, cứ thế tiếp tục. Vậy $n$ công tắc có $2^n$ trạng thái.

| Số công tắc | 1 | 2 | 3 | 4 | 8 | 32 |
|---|---:|---:|---:|---:|---:|---:|
| Số vector | 2 | 4 | 8 | 16 | 256 | 4.294.967.296 |

Và mỗi vector là vector đối của chính nó, vì $\mathbf v+\mathbf v=\mathbf 0$. Mặt phẳng của xứ này, $\mathbb F_2^{\,2}$, có bốn điểm. Một đường thẳng qua gốc có hai điểm, là gốc và một điểm nữa, vì chỉ nhân được với $0$ và với $1$.

![Hình 3. Toàn bộ mặt phẳng trên trường chỉ có hai số. Mặt phẳng có bốn điểm và ba đường thẳng qua 0, mỗi đường có hai điểm.](figs/03-vi.svg)

Ở đây qua cổng cũng dễ hơn. Một phần của không gian phải có vector không và mọi tổng. Cổng thứ ba hỏi về các bội, nhưng $0\mathbf v$ là vector không và $1\mathbf v$ là $\mathbf v$, nên nó chẳng còn gì để hỏi. Hãy lấy các từ ba chữ số có một số chẵn số một, là $000$, $110$, $101$ và $011$. Vector không có mặt. Cộng hai từ như thế thì chỗ nào hai số một gặp nhau, chúng cùng biến mất, mỗi lần mất hai, nên số lượng số một vẫn chẵn. Các từ chẵn làm thành một không gian con, và đó là không gian sinh bởi $110$ và $101$.

## Bức điện có vết mực

Bà chủ ngôi nhà cuối phố ngày xưa làm ở nhà dây thép, và bà biết không gian con này dùng để làm gì. Có người muốn gửi từ $1011$, mà dọc đường một chữ số có thể bị nhòe mực, khiến $1$ bị đọc thành $0$ hoặc ngược lại. Bà gửi đi $10111$. Chữ số thêm vào làm cho số lượng số một là chẵn. Như vậy mọi từ được gửi đều nằm trong không gian con các từ chẵn, và một vết nhòe luôn đẩy từ ấy ra ngoài, vì nó làm số lượng số một tăng hay giảm đúng một đơn vị. Nhận được một từ lẻ là biết có chỗ sai. Cách này dùng được khi có một vết nhòe. Hai vết nhòe thì từ quay lại không gian con, và không ai hay biết.

![Hình 4. Tám từ có ba chữ số. Các từ chẵn màu xanh. Một vết nhòe là một bước dọc theo cạnh, và từ chỗ xanh bước đi thì luôn tới một từ lẻ.](figs/04-vi.svg)

Thế là bà biết *có* vết nhòe, nhưng không biết ở đâu. Muốn biết thì phải thêm nhiều chữ số hơn. Từ được gửi bây giờ có bảy chỗ, bốn chữ số $1,0,1,1$ đứng ở chỗ $3$, $5$, $6$ và $7$. Các chỗ $1$, $2$ và $4$ dành cho việc kiểm tra. Mỗi chỗ kiểm tra thuộc về một nhóm, và được chọn sao cho nhóm của nó có một số chẵn số một. Ta được $0110011$. Bây giờ cho một vết mực rơi vào chỗ $5$, và từ nhận được là $0110111$. Người nhận xem lại từng nhóm.

| Nhóm | Xem các chỗ | Đọc được | Số lượng số một | Trả lời |
|---|---|---|---|---:|
| 1 | 1, 3, 5, 7 | 0, 1, 1, 1 | lẻ | $1$ |
| 2 | 2, 3, 6, 7 | 1, 1, 1, 1 | chẵn | $0$ |
| 4 | 4, 5, 6, 7 | 0, 1, 1, 1 | lẻ | $1$ |

Cộng tên của các nhóm lẻ lại, $1+4=5$, lần này dùng phép cộng bình thường. Vết mực ở chỗ $5$. Không phải ăn may, vì các nhóm được lập ra để làm việc này. Mỗi chỗ từ $1$ đến $7$ là tổng của vài số trong ba số $1$, $2$, $4$ theo đúng một cách, và nó được xếp vào đúng những nhóm ấy. Vết mực ở chỗ $5=1+4$ làm hỏng nhóm $1$ và nhóm $4$, không động đến nhóm nào khác. Mà ở xứ chỉ có hai số, biết chỗ sai là biết cách sửa. Không phải $1$ thì là $0$.

![Hình 5. Bảy chỗ và ba nhóm. Vết mực ở chỗ 5 nằm trong nhóm 1 và nhóm 4.](figs/05-vi.svg)

Đây là một người quen cũ. Ba lần kiểm tra là ba phương trình có vế phải bằng không, nên các từ đúng làm thành một không gian nghiệm, lần này là trên $\mathbb F_2$. Còn $1,0,1$ là thứ cỗ máy trả ra cho một từ không nằm trong đó.

## Những gì phải để lại

Tổ hợp tuyến tính, không gian sinh, không gian con, không gian cột và không gian nghiệm chỉ cần bốn phép tính. Sang trường nào chúng cũng đi theo được, cùng với mọi chứng minh. Những thứ khác thì phải ở lại biên giới. Ở đây không có độ dài và góc. Nếu thử kiểm tra góc vuông như với mũi tên thường, nghĩa là nhân từng vị trí rồi cộng lại, thì $(1;1)$ cho $1+1=0$, và hóa ra nó vuông góc với chính nó. Ở đây cũng không có gì "ở giữa", vì giữa $0$ và $1$ chẳng có số nào. Và không được chia đôi, vì $2=1+1=0$. Cách tách hai cái loa đến đây thì hỏng. Giống nhau và đối nhau trở thành một, vì $-d=d$.

![Hình 6. Những gì đi theo được sang trường có hai số, và những gì phải ở lại biên giới.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ chiếc hộp công tắc đến một từ được sửa đúng.](figs/07-vi.svg)

Vậy những con số dùng để nhân không nhất thiết phải là số thực. Chúng phải làm thành một trường, và chiếc hộp ở hành lang, trên trường có hai số của nó, là một thế giới gồm mười sáu vector. Người đưa thư giao lá thư cuối cùng, bấm cả bốn công tắc, bấm lại lần nữa, và mọi thứ y như trước khi ông đến.

Alice dốc hết túi ra bàn trong xưởng. Mũi tên của cả một chương nằm đó, và lúc này cô ngờ rằng không phải cái nào cũng cần. Bỏ được những mũi tên nào mà vẫn đi được khắp nơi?

## Bí mật toán học

> **Định nghĩa.** Một **trường** là một tập hợp số có $0\neq1$, trong đó ta cộng, trừ, nhân được, và chia được cho mọi số khác $0$, sao cho các quy tắc quen thuộc vẫn đúng: $a+b=b+a$, $ab=ba$, $(a+b)+c=a+(b+c)$, $(ab)c=a(bc)$, $a(b+c)=ab+ac$, $0+a=a$ và $1a=a$. **Không gian vector trên trường** $F$ được định nghĩa bằng chính mười điều luật như trước, với các số dùng để nhân lấy từ $F$.
>
> **Ví dụ.** $\mathbb F_2=\{0,1\}$ với $1+1=0$ là một trường, và $\mathbb F_2^{\,n}$ là một không gian vector trên trường ấy, có $2^n$ vector. Một tập con của nó là không gian con khi và chỉ khi có $\mathbf 0$ và có tổng của hai phần tử bất kỳ của mình.
>
> **Định lý.** Một từ có bảy chữ số thỏa mãn ba lần kiểm tra ở Hình 5 được gửi đi, và khi đến nơi có nhiều nhất một chữ số sai. Nếu cả ba câu trả lời là $0$ thì không có chữ số nào sai. Nếu không, tổng $1a+2b+4c$ là chỗ của chữ số sai, với $a$, $b$, $c$ là câu trả lời của các nhóm $1$, $2$ và $4$.

Cách đọc ký hiệu: chữ $F$ là chữ đầu của *field*, số $2$ nhỏ ở dưới cho biết trường có mấy số, còn chữ $n$ nhỏ ở trên cho biết danh sách có mấy vị trí.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trường | Hai đứa trẻ và một cái bánh | Biết số nào được dùng để nhân với vector |
| $1+1=0$ | Công tắc bị bấm hai lần | Làm tính với bật và tắt |
| $\mathbb F_2^{\,n}$ | Chiếc hộp có $n$ công tắc | Coi các từ gồm không và một là vector |
| Các từ chẵn | Một vết nhòe đẩy từ ra khỏi không gian con | Nhận ra có lỗi |
| Ba nhóm | Vết mực nằm ở chỗ các nhóm lẻ gặp nhau | Tìm ra lỗi và sửa |
| Những gì phải để lại | Biên giới, và các góc đứng ở bên kia | Không dùng một hình vẽ ở nơi nó không còn đúng |

## Thử nghĩ xem

1. Đồng hồ có bốn giờ mang các số $0,1,2,3$, và trên đó $2+2=0$. Hệ thống này có phải là một trường không?
2. Với mã có bảy chỗ, người ta nhận được từ $1000110$, trong đó có nhiều nhất một chữ số sai. Từ nào đã được gửi, và bốn chữ số người gửi muốn nói là gì?
3. Các từ có ba chữ số với một số *lẻ* số một có làm thành không gian con của $\mathbb F_2^{\,3}$ không?

::: {.answers}
**Lời giải.** 1. Không. Phải chia được $1$ cho $2$, nhưng trên đồng hồ này hai lần $0,1,2,3$ là $0,2,0,2$, không bao giờ là $1$. 2. Nhóm 1 đọc được $1,0,1,0$, chẵn. Nhóm 2 đọc được $0,0,1,0$, lẻ. Nhóm 4 đọc được $0,1,1,0$, chẵn. Vậy chỗ $2$ sai, và từ được gửi là $1100110$. Vết mực rơi đúng vào một chữ số kiểm tra, còn bốn chữ số ở các chỗ $3,5,6,7$ là $0110$. 3. Không. Thiếu vector không, và tổng của hai từ lẻ là một từ chẵn.
:::

## Ghi chú lịch sử

**Sáng thứ hai không có gì để nộp.** Năm 1947, Richard Hamming giao cho máy tính ở Bell Labs một bài toán chạy qua cuối tuần. Đồng nghiệp đang cần kết quả, nhưng đến thứ hai ông phát hiện máy đã tính sai ngay từ đoạn đầu, và ông không có gì để đưa cho họ. Máy thêm vào mỗi khối một chữ số để tổng các chữ số của khối là chẵn, nhờ vậy nhận ra được lỗi. Hamming nghĩ, nếu máy biết là có lỗi thì hẳn cũng phải biết được lỗi ở đâu. Bài báo của ông về các mã phát hiện và sửa lỗi ra mắt tháng 4 năm 1950. Những mã như mã bảy chỗ trong truyện này được gọi là mã Hamming.

*Nguồn: "Richard Wesley Hamming", MacTutor History of Mathematics Archive, Đại học St Andrews.*
