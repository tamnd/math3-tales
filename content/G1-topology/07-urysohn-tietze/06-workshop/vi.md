---
title: Xưởng vẽ dưới mái nhà
form: 2
quote: "Kẻ một đường, trượt. Kẻ đường nữa sát hơn, lại trượt. Mà tôi có nhúc nhích tí nào đâu."
by: "Một trong năm con bọ trên dải màu"
---

Cửa xưởng để ngỏ mà bên trong không có ai. Bác Victor sang nhà thợ đóng khung rồi. Trên chiếc bàn lớn có chồng phim trong, mấy cây cọ, chiếc phong bì với ba màu xám, và chín cái ly uống trà còn trống, ai đó đã xếp thành hàng. Có một mẩu giấy ghi: "Cứ sờ thoải mái. Nhớ rửa ly." Vậy mời bạn vào ngồi.

## Phòng thí nghiệm

### 1. Con bọ và các đường viền

Trò này dành cho chồng phim trong. Một dải màu đi từ đen, mang số $0$, đến trắng, mang số $1$. Lượt đầu, bác Victor vẽ một đường viền ở $\frac12$. Lượt thứ hai, bác chia đôi cả hai khe, ở $\frac14$ và $\frac34$. Cứ thế, mỗi lượt lại đặt một đường viền mới vào chính giữa từng khe. Trên dải màu có một trong năm con bọ, và sắc độ dưới chân con bọ là $\frac12$, $\frac38$, $\frac58$, $\frac13$ hoặc $0{,}7$.

::: {.play #hidden-beetle}
![](figs/01-vi.svg)

**Trong năm con bọ, con nào sẽ có lúc đậu đúng trên một đường viền?** Hãy nói to câu trả lời của bạn, chọn một con bọ, rồi thêm đường viền từng lượt một.

Trên giấy thì làm thế này. Vẽ một đoạn thẳng dài $16$ xentimét và đánh dấu con bọ ở chỗ bằng sắc độ nhân với $16$. Đánh dấu điểm chính giữa, rồi điểm chính giữa của nửa có con bọ, rồi lại điểm chính giữa của phần ấy. Sau mỗi lượt, ghi hai số nằm cạnh con bọ.
:::

Kết quả là thế này. Bạn đoán xong rồi hãy đọc.

| Con bọ | Lượt 1 | Lượt 2 | Lượt 3 | Lượt 4 | Lượt 5 |
|---|---|---|---|---|---|
| 1/2 | **đúng 1/2** | | | | |
| 3/8 | 0 đến 1/2 | 1/4 đến 1/2 | **đúng 3/8** | | |
| 5/8 | 1/2 đến 1 | 1/2 đến 3/4 | **đúng 5/8** | | |
| 1/3 | 0 đến 1/2 | 1/4 đến 1/2 | 1/4 đến 3/8 | 5/16 đến 3/8 | 5/16 đến 11/32 |
| 0,7 | 1/2 đến 1 | 1/2 đến 3/4 | 5/8 đến 3/4 | 11/16 đến 3/4 | 11/16 đến 23/32 |

Hai con bọ không bao giờ có đường viền của riêng mình. Số nào ghi trên phim cũng là phân số có mẫu $2$, $4$, $8$, $16$, vân vân. Nếu $\frac13$ là một phân số như thế thì phải có một lũy thừa của $2$ chia hết cho $3$. Còn $0{,}7=\frac7{10}$ thì đòi một lũy thừa của $2$ chia hết cho $5$. Mà lũy thừa của $2$ chỉ toàn thừa số $2$ nhân với nhau, nên không chia hết cho $3$, cũng không chia hết cho $5$. Dù vậy, khe chứa con bọ cứ mỗi lượt lại hẹp đi một nửa, nên chỉ có một sắc độ nằm lọt trong mọi khe của con bọ. Bức tranh biết sắc độ của mọi chỗ, dù chỉ có ít chỗ nằm trên đường viền.

### 2. Chín ly trà

Bạn cần chín cái ly, một thìa cà phê, trà đen đậm đã nguội, và nước. Xếp ly thành một hàng. Ly 1 đổ $36$ thìa trà, ly 9 đổ $36$ thìa nước. Bảy ly còn lại để trống. Bây giờ bắt đầu pha, lần nào cũng lấy hai phần bằng nhau từ hai ly, đổ vào ly trống ở chính giữa hai ly ấy.

Lượt một: $16$ thìa từ ly 1 và $16$ thìa từ ly 9 đổ vào ly 5. Lượt hai: $8$ và $8$, từ ly 1 và ly 5 đổ vào ly 3, từ ly 5 và ly 9 đổ vào ly 7. Lượt ba: $4$ và $4$ cho mỗi ly 2, 4, 6, 8, lấy từ hai ly bên cạnh. Trước khi làm, bạn hãy đoán: cuối cùng ly nào đầy nhất?

![Hình 1. Chín cái ly trước lượt một và sau mỗi lượt. Số ghi trên ly là số thìa.](figs/02-vi.svg)

| Ly | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Số thìa lúc cuối | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| Phần nước | 0 | 1/8 | 1/4 | 3/8 | 1/2 | 5/8 | 3/4 | 7/8 | 1 |

Chẳng ly nào đầy nhất. Ly 5 bận rộn nhất, nhận vào $32$ thìa rồi cho đi $24$ thìa. Bạn hãy soi cả hàng ly trước cửa sổ. Bạn vừa làm lại các đường viền của ba lượt, dùng trà thay cho mực: ly ở giữa luôn là trung bình của hai ly bên cạnh, và giữa hai ly lúc nào cũng còn chỗ cho một ly nữa. Từ ly 8 sang ly 9 bạn có thấy một bậc không? Thêm hai lượt nữa thì có $33$ ly, và khi ấy có lẽ không ai chỉ ra được trà hết ở ly nào.

### 3. Một con số bằng nhiều lớp mỏng

Trò này cần một người bạn và hai tờ giấy. Người kia nghĩ một số từ $-1$ đến $1$ và viết ra giấy. Bạn bắt đầu với tổng bằng $0$, và biết rằng tổng ấy lệch với số bí mật nhiều nhất là $1$. Số $1$ ấy gọi là **mức chặn**. Mỗi lượt, bạn đọc cho người kia hai số, là tổng của bạn và một phần ba của mức chặn, rồi hỏi: muốn tới số bí mật thì phải cộng thêm ít nhất chừng ấy, phải bớt đi ít nhất chừng ấy, hay chưa tới mức ấy? Người kia nhìn số của mình rồi trả lời "cộng", "bớt" hoặc "để nguyên", và bạn làm đúng như thế với một phần ba ấy. Rồi nhân mức chặn với $\frac23$, và sang lượt sau.

Với số $0{,}8$ thì diễn ra như sau. Các số đã được làm tròn.

| Lượt | Một phần ba của mức chặn | Trả lời | Tổng của bạn | Còn thiếu | Mức chặn mới |
|---:|---:|---|---:|---:|---:|
| 1 | 0,333 | cộng | 0,333 | 0,467 | 0,667 |
| 2 | 0,222 | cộng | 0,556 | 0,244 | 0,444 |
| 3 | 0,148 | cộng | 0,704 | 0,096 | 0,296 |
| 4 | 0,099 | để nguyên | 0,704 | 0,096 | 0,198 |
| 5 | 0,066 | cộng | 0,770 | 0,030 | 0,132 |

![Hình 2. Lượt đầu tiên. Trả lời thế nào thì sau đó cũng chỉ còn thiếu nhiều nhất 2/3.](figs/03-vi.svg)

Cần bao nhiêu lượt để chắc chắn chỉ còn cách chưa tới $0{,}01$? Mười hai lượt, vì $\left(\frac23\right)^{11}$ vẫn lớn hơn $0{,}01$ một chút, còn $\left(\frac23\right)^{12}$ chỉ khoảng $0{,}008$. Bây giờ hãy tưởng tượng ở mỗi chỗ của bức tranh có một người bạn, mỗi người giữ một số riêng, và tất cả cùng trả lời một lượt. Phần bạn cộng thêm trong một lượt khi ấy là một lớp màu mỏng cho bức tranh có mảng trắng, còn tổng của bạn là cả chồng lớp màu tính tới lúc đó.

Nhưng có một chỗ hỏng. Hai chỗ sát nhau có thể giữ hai số gần như bằng nhau, $0{,}33$ và $0{,}34$. Ở lượt đầu, một bên trả lời "để nguyên", bên kia trả lời "cộng", thế là giữa hai chỗ ấy lớp màu nhảy từ $0$ lên $\frac13$. Đó là một chỗ gợn. Vì thế Tietze cần tới bổ đề Urysohn. Bổ đề cho một lớp màu có đủ một phần ba ở hai phần ngoài của Hình 2, còn ở phần giữa thì đi từ bên này sang bên kia mà không có chỗ gợn.

## Câu đố

Bốn câu đầu làm nhanh thôi. Câu 5 và câu 8 thì nên nhìn lại lần nữa.

1. Một con đường đi từ $0$ đến $6$. Từ đầu đường đến $1$ là đen, từ $4$ trở đi là trắng. Ở quãng giữa, sắc độ bằng khoảng cách tới phần đen chia cho tổng khoảng cách tới hai phần. Chỗ $2$ có sắc độ nào? Màu xám ở chính giữa đen và trắng nằm ở đâu?
2. Sau bao nhiêu lượt chia đôi thì hai số cạnh nhau trên chồng phim hơn kém nhau chưa tới $\frac1{1000}$? Đến lúc ấy đã vẽ bao nhiêu đường viền?
3. Trên một con đường từ $0$ đến $4$, tờ phim mang số $r$ phủ mọi chỗ trước $1+2r$. Sắc độ của chỗ $2{,}5$ là bao nhiêu? Còn của chỗ $0{,}5$ và chỗ $3{,}5$?
4. Một bức tranh được vẽ nốt bằng nhiều lớp mỏng. Lớp đầu dày $\frac13$, mỗi lớp sau dày bằng $\frac23$ lớp ngay trước. Một chỗ cần có số $1$ và lớp nào cũng được quét đủ độ dày. Sau ba lớp đã quét được bao nhiêu, còn thiếu bao nhiêu?
5. Trong một thế giới chuẩn tắc, mỗi chỗ riêng lẻ là một tập đóng. Một bức tranh mới xong có hai chỗ, một chỗ mang sắc độ $0{,}2$, một chỗ mang sắc độ $0{,}9$. Hãy vẽ nốt bức tranh sao cho không có chỗ gợn, chỉ dùng một bức tranh của Urysohn mà không cần quét nhiều lớp.
6. Hai họa sĩ có các phần cộng lại bằng $1$ ở mỗi chỗ. Ba người thợ thếp vàng cũng có các phần của họ, cộng lại bằng $1$ ở mỗi chỗ. Với mỗi họa sĩ và mỗi người thợ, hãy nhân hai phần với nhau. Sáu tích cộng lại bằng bao nhiêu?
7. Sáu họa sĩ với các vùng như trong phòng khiêu vũ muốn mỗi người có phần $\frac16$ ở khắp nơi. Các vùng của họ phải thế nào?
8. Người ta phá bức tường ở cuối đường Ven Hồ, và con đường thành một cái vòng khép kín. Bây giờ hai bức tranh đầu đã đủ làm địa chỉ tốt chưa?
9. Một thế giới chỉ có ba ngôi nhà, và mỗi ngôi nhà riêng lẻ là một tập đóng. Hãy chứng tỏ rằng ở đây, tô xám thế nào cũng được một bức tranh không có chỗ gợn.

::: {.answers}
**Lời giải.**

1. Chỗ $2$ cách hai phần $1$ và $2$, nên sắc độ là $\frac1{1+2}=\frac13$. Màu xám chính giữa nằm ở chỗ hai khoảng cách bằng nhau, tức là $2{,}5$.
2. Sau $10$ lượt, hai số hơn kém nhau $\frac1{1024}$, còn sau $9$ lượt vẫn là $\frac1{512}$. Mười lượt vẽ tất cả $1+2+4+\dots+512=1023$ đường viền.
3. Chỗ $2{,}5$ nằm trên đường viền có $1+2r=2{,}5$, nên sắc độ là $\frac34$. Chỗ $0{,}5$ nằm trong mọi tờ, dù số của tờ ấy nhỏ đến đâu, nên sắc độ là $0$. Chỗ $3{,}5$ không nằm trong tờ nào, vì đường viền cuối cùng ở $3$, nên sắc độ là $1$.
4. Các lớp dày $\frac13$, $\frac29$ và $\frac4{27}$, cộng lại là $\frac{19}{27}$. Vậy còn thiếu $\frac8{27}$, và đó là $\left(\frac23\right)^3$.
5. Hai chỗ ấy là hai tập đóng không có điểm chung. Vậy bổ đề cho một bức tranh $f$ bằng $0$ ở chỗ thứ nhất và bằng $1$ ở chỗ thứ hai. Lấy $0{,}2+0{,}7\cdot f$. Bức tranh này bằng $0{,}2$ ở chỗ thứ nhất, bằng $0{,}9$ ở chỗ thứ hai, chỗ nào cũng nằm giữa hai số ấy, và không có chỗ gợn vì $f$ không có.
6. Bằng $1$. Tổng của cả sáu tích là tổng thứ nhất nhân với tổng thứ hai, tức là $1\cdot1$. Họa sĩ và thợ thếp vàng gộp lại cũng cho một phân hoạch đơn vị.
7. Vùng nào cũng phải là cả bức tường. Họa sĩ có phần $\frac16$ ở mọi chỗ thì giá của người ấy là cả bức tường, mà giá phải nằm trong vùng.
8. Đủ rồi. Cuối đường và nhà gác cổng bây giờ gần nhau thật, nên danh sách của chúng gần nhau là đúng. Vẫn hai bức tranh ấy, dở với thế giới này mà tốt với thế giới kia.
9. Một tập gồm một hoặc hai ngôi nhà là tập đóng, vì được ghép từ nhiều nhất hai tập đóng. Vậy phần còn lại là tập mở, và mỗi ngôi nhà riêng lẻ là một tập mở. Mỗi nhà là một vùng riêng, trong đó không có nhà nào khác, nên hai nhà mang hai sắc độ khác hẳn nhau cũng không sinh ra chỗ gợn.
:::

## Sổ tay của cả chương

| Câu hỏi | Trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Đo được thì đi từ đen đến trắng bằng cách nào? | Khoảng cách tới phần đen, chia cho tổng hai khoảng cách | Hai tập phải đóng và không có điểm chung |
| Còn khi không có khoảng cách? | Đường viền lồng trong đường viền, mang các số $\frac12$, $\frac14$, $\frac34$, vân vân (Urysohn) | Không gian phải chuẩn tắc |
| Một bức tranh dở dang có vẽ nốt được không? | Được, bằng nhiều lớp mỏng. Sau mỗi lớp, sai số chỉ còn nhiều nhất $\frac23$ lúc trước (Tietze) | Phần đã xong phải đóng, và màu phải là số |
| Nhiều bức tranh ở từng vùng thành một bức bằng cách nào? | Nhờ các phần cộng lại bằng $1$ | Phần nào cũng dừng trước khi hết vùng |
| Lấy đâu ra các phần ấy? | Làm cọ trước, rồi chia cho tổng | Ở mỗi chỗ phải có ít nhất một cây cọ làm việc |
| Các bức tranh có nói được một điểm nằm ở đâu không? | Có, nếu với mỗi điểm và mỗi tập đóng không chứa điểm ấy đều có bức tranh đi từ $0$ đến $1$ | Danh sách khác nhau thôi thì chưa đủ |
| Những thế giới nào nằm vừa trong một khối lập phương? | Đúng những thế giới hoàn toàn chính quy | Khối lập phương có thể cần vô hạn hướng |

::: {.verse}
**Nhớ rửa ly**

| Cửa không khóa, chẳng có ai,
| Chín ly từ đậm nhạt hoài tới trong.
| Có con bọ đậu ngóng trông,
| Đường viền vẽ mãi mà không trúng đâu.
| Rửa ly, cọ ướt để sau,
| Bức tường đã hóa dòng sâu xong rồi.
| Thư đi tới cửa từng nơi,
| Chiều còn sớm chán, mời ngồi lại chơi.
:::

## Cánh cửa tiếp theo

Tối đến, Alice quay lại thì ly đã rửa sạch, nhưng bên cạnh vẫn còn mấy hạt đường cát. Một con kiến đang bò tới đó. Sau một phút, con kiến còn cách $8$ xentimét, sau hai phút còn $4$, sau ba phút còn $2$, sau bốn phút còn $1$. Alice ghi nhỏ các số $1$, $2$, $3$, $4$ bên cạnh từng chỗ. Con kiến sẽ đến gần bao nhiêu cũng được, và danh sách của cô có số cho từng bước một.

![Hình 3. Con kiến đang bò tới chỗ đường cát, với số thứ tự của từng phút.](figs/04-vi.svg)

"Lúc nào chẳng thế," Oliver nói. "Đã đến gần mãi thì bước nào cũng đếm được: một, hai, ba."

Giáo sư Abel không trả lời. Ông với lấy cái rây bột treo cạnh lò, đặt xuống bàn, ngay bên con kiến. Rồi ông đặt bên cạnh một cái rây mắt nhỏ hơn, rồi tới cái lọc trà, mắt còn nhỏ hơn nữa. "Mấy cái này cũng nhỏ dần, nhỏ mãi đấy chứ," ông nói. "Mà có thấy ghi số nào đâu."

Một con kiến cứ đến gần mãi thì có phải lúc nào cũng cần một danh sách mang các số $1$, $2$, $3$ không?
